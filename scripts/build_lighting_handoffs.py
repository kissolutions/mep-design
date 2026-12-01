"""Build offline lighting QC and COMcheck adapter inputs from a reviewed manifest."""

import argparse
from collections import defaultdict
from decimal import Decimal
import json
from pathlib import Path

from jsonschema import Draft202012Validator


SCHEMA = Path(__file__).resolve().parents[1] / "schemas" / "lighting-manifest-v0.1.schema.json"


def index(records, field, label):
    result = {}
    for record in records:
        value = record[field]
        if value in result:
            raise ValueError(f"Duplicate {label}: {value}")
        result[value] = record
    return result


def require_ref(key, records, context):
    if key not in records:
        raise ValueError(f"{context} references missing ID {key!r}")
    return records[key]


def ancestors(zone_id, zones):
    chain = []
    while zone_id is not None:
        if zone_id in chain:
            raise ValueError(f"Cycle in functional zones: {zone_id}")
        zone = require_ref(zone_id, zones, "Parent zone")
        chain.append(zone_id)
        zone_id = zone["parent_zone_id"]
    return chain


def validate_links(manifest):
    sources = index(manifest["sources"], "id", "source ID")
    frames = index(manifest["frames"], "id", "frame ID")
    spaces = index(manifest["spaces"], "id", "Space ID")
    zones = index(manifest["zones"], "id", "functional zone ID")
    daylight = index(manifest["daylight_areas"], "id", "daylight area ID")
    types = index(manifest["fixture_types"], "id", "fixture type ID")
    fixtures = index(manifest["fixtures"], "id", "fixture occurrence or group ID")

    marks = set()
    for fixture_type in types.values():
        mark = fixture_type["mark"].strip().casefold()
        if mark in marks:
            raise ValueError(f"Ambiguous schedule mark: {fixture_type['mark']}")
        marks.add(mark)

    for record in [*frames.values(), *spaces.values(), *zones.values(), *daylight.values(),
                   *types.values(), *fixtures.values()]:
        for source_id in record["source_refs"]:
            require_ref(source_id, sources, record["id"])
        for geometry in record.get("geometry", []):
            frame = require_ref(geometry["frame_id"], frames, record["id"])
            if record.get("level") and frame["level"] != record["level"]:
                raise ValueError(f"{record['id']} geometry disagrees with its served level")

    for space in spaces.values():
        host = space.get("nested_in")
        lineage = {space["id"]}
        while host is not None:
            if host in lineage:
                raise ValueError(f"Cycle in nested Spaces: {host}")
            lineage.add(host)
            host = require_ref(host, spaces, space["id"]).get("nested_in")

    zone_chains = {zone_id: ancestors(zone_id, zones) for zone_id in zones}
    containers = {zone["parent_zone_id"] for zone in zones.values() if zone["parent_zone_id"]}
    for zone_id, zone in zones.items():
        for space_id in zone["space_ids"]:
            require_ref(space_id, spaces, zone_id)
        if zone["label_mode"] == "room" and len(zone["space_ids"]) != 1:
            raise ValueError(f"Whole-room zone {zone_id} must serve one Space")
        if zone["label_mode"] == "named" and zone["label"] is None:
            raise ValueError(f"Named functional zone {zone_id} requires a label")
        parent = zone["parent_zone_id"]
        if parent is not None and not set(zone["space_ids"]).issubset(zones[parent]["space_ids"]):
            raise ValueError(f"{zone_id} serves a Space outside parent {parent}")

    occurrence_keys = set()
    point_names = set()
    for fixture_id, fixture in fixtures.items():
        space = require_ref(fixture["space_id"], spaces, fixture_id)
        if fixture["fixture_type_id"] is not None:
            require_ref(fixture["fixture_type_id"], types, fixture_id)
        if fixture["source_kind"] != "reviewed_count" and fixture["quantity"] != 1:
            raise ValueError(f"Physical fixture {fixture_id} must have quantity 1")
        occurrence = (fixture["source_kind"], fixture["source_object_id"])
        if occurrence in occurrence_keys:
            raise ValueError(f"Duplicate source fixture or reviewed count group: {occurrence[1]}")
        occurrence_keys.add(occurrence)
        if name := fixture.get("light_point_name"):
            folded_name = name.strip().casefold()
            if folded_name in point_names:
                raise ValueError(f"Duplicate Light Point name: {name}")
            point_names.add(folded_name)
            label = fixture.get("label")
            if label is not None and label != name and not fixture.get("label_override_ref"):
                raise ValueError(f"{fixture_id} display label differs from its Light Point name without review")
        zone_id = fixture["zone_id"]
        if zone_id is not None:
            zone = require_ref(zone_id, zones, fixture_id)
            if zone_id in containers or space["id"] not in zone["space_ids"]:
                raise ValueError(f"{fixture_id} must reference a leaf serving {space['id']}")
        if anchor := fixture.get("anchor"):
            frame = require_ref(anchor["frame_id"], frames, fixture_id)
            if space["level"] is not None and frame["level"] != space["level"]:
                raise ValueError(f"{fixture_id} anchor disagrees with the served level")

    for area in daylight.values():
        for space_id in area["space_ids"]:
            require_ref(space_id, spaces, area["id"])
        for fixture_id in area["fixture_ids"]:
            fixture = require_ref(fixture_id, fixtures, area["id"])
            if fixture["space_id"] not in area["space_ids"]:
                raise ValueError(f"{area['id']} includes fixture {fixture_id} from another Space")

    code_analysis = index(manifest.get("room_code_analysis", []), "space_id", "room code analysis")
    for space_id, review in code_analysis.items():
        require_ref(space_id, spaces, "Room-to-Energy-Code analysis")
        for record in [review, *review["functions"]]:
            for source_id in record["source_refs"]:
                require_ref(source_id, sources, space_id)

    return spaces, zones, daylight, types, fixtures, frames, zone_chains, code_analysis


def qty_and_watts(rows, types):
    quantity = sum(row["quantity"] for row in rows)
    watts = [types.get(row["fixture_type_id"], {}).get("watts") for row in rows]
    if None in watts:
        return {"quantity": quantity, "connected_watts": None}
    total = sum((Decimal(str(value)) * row["quantity"] for row, value in zip(rows, watts)), Decimal(0))
    return {"quantity": quantity, "connected_watts": float(total)}


def lighting_qc(spaces, zones, daylight, types, fixtures, frames, zone_chains):
    room_fixtures = defaultdict(list)
    zone_fixtures = defaultdict(list)
    in_scope = []
    findings = []

    def flag(record_id, message):
        findings.append({"record_id": record_id, "message": message})

    for fixture in fixtures.values():
        room_fixtures[fixture["space_id"]].append(fixture)
        if spaces[fixture["space_id"]]["scope"] != "included":
            flag(fixture["id"], "Fixture is outside included room scope and needs disposition.")
            continue
        in_scope.append(fixture)
        zone_id = fixture["zone_id"]
        if zone_id is None:
            flag(fixture["id"], "Functional leaf assignment is unresolved.")
        else:
            for zone_id in zone_chains[zone_id]:
                zone_fixtures[zone_id].append(fixture)
        if not fixture["review_ref"]:
            flag(fixture["id"], "Fixture occurrence or group has no recorded acceptance.")
        if types.get(fixture["fixture_type_id"], {}).get("watts") is None:
            flag(fixture["id"], "Fixture schedule watts are unresolved.")
        if fixture["source_kind"] == "reviewed_count":
            flag(fixture["id"], "Reviewed count only. Geometry and native placement require individual occurrences.")
        else:
            anchor = fixture.get("anchor")
            if not anchor or not frames[anchor["frame_id"]]["registration_ref"]:
                flag(fixture["id"], "Fixture anchor needs a verified frame for spatial QC and CAD work.")

    for space in spaces.values():
        if space["scope"] == "unresolved":
            flag(space["id"], "Room scope is unresolved.")
        if space["scope"] != "included":
            continue
        if not space["review_ref"] or not space["fixture_coverage_review_ref"] or space["fixture_coverage"] == "unknown":
            flag(space["id"], "Room or fixture coverage review is pending.")
        if space["fixture_coverage"] == "none" and room_fixtures[space["id"]]:
            flag(space["id"], "Room has fixtures despite a reviewed no-fixture disposition.")

    for record in [*zones.values(), *daylight.values()]:
        if not record["review_ref"]:
            flag(record["id"], "Zone or daylight decision is pending.")
        if not record["geometry"] or any(
            not frames[geometry["frame_id"]]["registration_ref"] for geometry in record["geometry"]
        ):
            flag(record["id"], "Zone geometry or frame registration needs spatial review.")

    return {
        "totals": qty_and_watts(in_scope, types),
        "rooms": [
            {"id": space_id, "scope": spaces[space_id]["scope"],
             "fixture_coverage": spaces[space_id]["fixture_coverage"], **qty_and_watts(room_fixtures[space_id], types)}
            for space_id in sorted(spaces)
        ],
        "functional_zones": [
            {"id": zone_id, "parent_zone_id": zones[zone_id]["parent_zone_id"], **qty_and_watts(zone_fixtures[zone_id], types)}
            for zone_id in sorted(zones)
        ],
        "daylight_areas": [
            {"id": area_id, "kind": area["kind"], **qty_and_watts(
                [fixtures[fixture_id] for fixture_id in area["fixture_ids"]
                 if spaces[fixtures[fixture_id]["space_id"]]["scope"] == "included"], types)}
            for area_id, area in sorted(daylight.items())
        ],
        "findings": findings,
    }, room_fixtures


def comcheck_inputs(manifest, spaces, zones, daylight, types, fixtures, room_fixtures, code_analysis):
    profile = manifest.get("comcheck")
    blockers = []

    def block(record_id, message):
        blockers.append({"record_id": record_id, "message": message})

    project_id = manifest["project_id"]
    if profile is None:
        block(project_id, "Reviewed COMcheck project settings and field mapping are pending.")
        return {"ready_for_adapter_trial": False, "blockers": blockers}

    revisions = manifest["input_revisions"]
    for name in ("code_basis", "fixture_takeoff"):
        if not revisions[name]:
            block(project_id, f"Missing {name} revision.")
    if fixtures and not revisions["fixture_schedule"]:
        block(project_id, "Missing fixture_schedule revision.")
    if zones and not revisions["zone_manifest"]:
        block(project_id, "Missing zone_manifest revision.")
    if profile["lighting_method"] != "space_by_space":
        block(project_id, "The v0.1 adapter handoff covers the space-by-space method.")
    if not profile["building_areas"]:
        block(project_id, "A reviewed Building Area is required.")

    areas = index(profile["building_areas"], "id", "Building Area ID")
    mappings = index(profile["space_mappings"], "space_id", "COMcheck Space mapping")
    sources = index(manifest["sources"], "id", "source ID")
    for area in areas.values():
        for source_id in area["source_refs"]:
            require_ref(source_id, sources, area["id"])
    for space_id, mapping in mappings.items():
        space = require_ref(space_id, spaces, "COMcheck Space mapping")
        require_ref(mapping["building_area_id"], areas, space_id)
        if space["scope"] != "included":
            block(space_id, "COMcheck mapping references a room outside included scope.")

    room_areas = defaultdict(list)
    rooms = []
    for space_id, space in sorted(spaces.items()):
        if space["scope"] == "unresolved":
            block(space_id, "Room scope is unresolved.")
        if space["scope"] != "included":
            if room_fixtures[space_id]:
                block(space_id, "Fixture rows remain under a room outside included scope.")
            continue
        if not space["review_ref"] or space["area_sq_ft"] is None or space["area_basis"] == "unknown":
            block(space_id, "Reviewed room area and area basis are required.")
        if not space["energy_code_space_type"]:
            block(space_id, "Reviewed energy-code room type is required.")
        analysis = code_analysis.get(space_id)
        if not analysis or not analysis["review_ref"] or not analysis["functions"]:
            block(space_id, "Reviewed Room-to-Energy-Code analysis is required.")
        elif analysis["daylight_disposition"] == "unresolved" or any(
            item["applicability"] == "unresolved" for item in analysis["functions"]
        ):
            block(space_id, "Code applicability or daylight disposition is unresolved.")
        if not space["fixture_coverage_review_ref"] or space["fixture_coverage"] == "unknown":
            block(space_id, "Room fixture coverage requires an explicit reviewed disposition.")
        if bool(room_fixtures[space_id]) != (space["fixture_coverage"] == "complete"):
            block(space_id, "Fixture rows disagree with the recorded coverage disposition.")
        if space_id not in mappings:
            block(space_id, "The reviewed COMcheck activity/Building Area mapping is missing.")
            continue
        mapping = mappings[space_id]
        area_id = mapping["building_area_id"]
        room_areas[area_id].append(space["area_sq_ft"])
        rooms.append({
            "space_id": space_id, "name": space["name"], "room_number": space["room_number"],
            "area_sq_ft": space["area_sq_ft"], "area_basis": space["area_basis"],
            "energy_code_space_type": space["energy_code_space_type"],
            "ceiling_height_ft": space.get("ceiling_height_ft"),
            "ceiling_height_basis": space.get("ceiling_height_basis"),
            "source_refs": space["source_refs"],
            "building_area_id": area_id, "activity_type": mapping["activity_type"],
            "mapping_review_ref": mapping["review_ref"],
        })

    if not rooms:
        block(project_id, "No included rooms have a reviewed activity/Building Area mapping.")
    building_areas = []
    for area_id, area in sorted(areas.items()):
        values = room_areas[area_id]
        if not values or None in values:
            block(area_id, "The Building Area lacks a fully quantified room mapping.")
            mapped_area = None
        else:
            mapped_area = sum(Decimal(str(value)) for value in values)
            if mapped_area != Decimal(str(area["floor_area_sq_ft"])) and not area.get("area_reconciliation_ref"):
                block(area_id, "Building Area and mapped rooms differ. Record the approved reconciliation.")
            mapped_area = float(mapped_area)
        building_areas.append({**area, "mapped_room_area_sq_ft": mapped_area})

    allowed_controls = set(profile["control_types"])
    unreviewed_daylight_members = {
        fixture_id for area in daylight.values() if not area["review_ref"] for fixture_id in area["fixture_ids"]
    }
    groups = defaultdict(list)
    signatures = defaultdict(set)
    for fixture_id, fixture in sorted(fixtures.items()):
        space_id = fixture["space_id"]
        if spaces[space_id]["scope"] != "included":
            continue
        fixture_type_id = fixture["fixture_type_id"]
        scope = fixture["comcheck_scope"]
        if not fixture["review_ref"] or not fixture["comcheck_review_ref"] or scope == "unresolved":
            block(fixture_id, "COMcheck fixture scope, quantity or controls have not been verified.")
        if scope != "included":
            continue
        if fixture_type_id is None:
            block(fixture_id, "Fixture type is unresolved.")
            continue
        definition = types[fixture_type_id]
        if definition["kind"] != "standard" or definition["watts"] is None or not definition["review_ref"]:
            block(fixture_type_id, "Fixture type/watts require verification or track-light handling.")
        if fixture_id in unreviewed_daylight_members:
            block(fixture_id, "The linked daylight assignment is pending review.")
        if fixture["zone_id"] is not None:
            if any(not zones[zone_id]["review_ref"] for zone_id in ancestors(fixture["zone_id"], zones)):
                block(fixture_id, "The applicable functional zone/parent review is pending.")
        elif fixture["source_kind"] != "reviewed_count":
            block(fixture_id, "Physical fixture requires a reviewed functional leaf assignment.")
        controls = fixture["comcheck_controls"]
        if controls is None:
            block(fixture_id, "COMcheck control disposition is unknown.")
        elif not set(controls).issubset(allowed_controls):
            block(fixture_id, "Control type is absent from the verified COMcheck profile.")
        signature = tuple(sorted(controls)) if controls is not None else None
        key = (space_id, fixture_type_id)
        signatures[key].add(signature)
        groups[(*key, signature)].append(fixture)

    for (space_id, type_id), values in signatures.items():
        if len(values) > 1 and not profile.get("mixed_controls_review_ref"):
            block(space_id, f"Distinct controls for {type_id} require a verified multi-assignment adapter mapping.")

    assignments = []
    for (space_id, type_id, controls), members in groups.items():
        assignments.append({
            "space_id": space_id, "fixture_type_id": type_id, "fixture_mark": types[type_id]["mark"],
            "comcheck_controls": list(controls) if controls is not None else None,
            "fixture_ids": [member["id"] for member in members],
            "watts_per_fixture": types[type_id]["watts"], **qty_and_watts(members, types),
        })
    return {
        "ready_for_adapter_trial": not blockers,
        "blockers": blockers,
        "profile": {key: profile[key] for key in ("project_name", "jurisdiction", "code", "edition",
                    "project_type", "lighting_method", "review_ref", "profile_ref", "control_types")},
        "mixed_controls_review_ref": profile.get("mixed_controls_review_ref"),
        "building_areas": building_areas,
        "rooms": rooms,
        "fixture_definitions": [types[key] for key in sorted({assignment["fixture_type_id"] for assignment in assignments})],
        "assignments": assignments,
        "totals": qty_and_watts([member for members in groups.values() for member in members], types),
    }


def build_report(manifest):
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    error = next(Draft202012Validator(schema).iter_errors(manifest), None)
    if error is not None:
        raise ValueError(f"{error.json_path}: {error.message}")
    spaces, zones, daylight, types, fixtures, frames, zone_chains, code_analysis = validate_links(manifest)
    qc, room_fixtures = lighting_qc(spaces, zones, daylight, types, fixtures, frames, zone_chains)
    return {
        "schema_version": "0.1.0",
        "project_id": manifest["project_id"],
        "manifest_revision": manifest["revision"],
        "input_revisions": manifest["input_revisions"],
        "lighting_qc": qc,
        "room_code_analysis": list(code_analysis.values()),
        "comcheck": comcheck_inputs(manifest, spaces, zones, daylight, types, fixtures, room_fixtures, code_analysis),
    }


def invalid_number(value):
    raise ValueError(f"Invalid JSON number: {value}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"), parse_constant=invalid_number)
        report = build_report(manifest)
        serialized = json.dumps(report, indent=2, allow_nan=False) + "\n"
        with args.output.open("x", encoding="utf-8") as output:
            output.write(serialized)
    except (OSError, ValueError) as error:
        parser.exit(2, f"{error}\n")


if __name__ == "__main__":
    main()
