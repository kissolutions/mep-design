"""Regression checks for fixture totals and safe COMcheck grouping."""

from copy import deepcopy
import json
from pathlib import Path
import unittest

from scripts.build_lighting_handoffs import build_report


EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "synthetic-lighting-manifest.json"


class LightingHandoffTests(unittest.TestCase):
    def setUp(self):
        self.manifest = json.loads(EXAMPLE.read_text(encoding="utf-8"))

    def test_parent_and_overlapping_daylight_areas_do_not_double_count(self):
        report = build_report(self.manifest)
        qc = report["lighting_qc"]
        self.assertEqual({"quantity": 2, "connected_watts": 51.0}, qc["totals"])
        self.assertEqual({"Z-EAST": 1, "Z-OFFICE": 2, "Z-WEST": 1},
                         {zone["id"]: zone["quantity"] for zone in qc["functional_zones"]})
        self.assertEqual({"DL-SIDE": 2, "DL-TOP": 1},
                         {area["id"]: area["quantity"] for area in qc["daylight_areas"]})
        handoff = report["comcheck"]
        self.assertTrue(handoff["ready_for_adapter_trial"])
        self.assertEqual(["RM-1", "RM-2"], [room["space_id"] for room in handoff["rooms"]])
        self.assertEqual(1, len(handoff["assignments"]))
        self.assertEqual(2, handoff["assignments"][0]["quantity"])

    def test_same_mark_with_different_control_sets_stays_separate(self):
        self.manifest["fixtures"][1]["comcheck_controls"] = []
        result = build_report(self.manifest)["comcheck"]
        self.assertFalse(result["ready_for_adapter_trial"])
        self.assertEqual([1, 1], [row["quantity"] for row in result["assignments"]])
        self.assertEqual([], result["assignments"][1]["comcheck_controls"])
        self.assertTrue(any("multi-assignment" in item["message"] for item in result["blockers"]))

    def test_unknown_controls_and_watts_are_distinct_from_demonstrated_zero(self):
        self.manifest["fixtures"][0]["comcheck_controls"] = None
        self.manifest["fixtures"][1]["comcheck_controls"] = []
        self.manifest["fixture_types"][0]["watts"] = None
        report = build_report(self.manifest)
        handoff = report["comcheck"]
        self.assertFalse(handoff["ready_for_adapter_trial"])
        self.assertEqual([None, []], [row["comcheck_controls"] for row in handoff["assignments"]])
        self.assertIsNone(report["lighting_qc"]["totals"]["connected_watts"])

    def test_reviewed_count_can_feed_legacy_comcheck_without_spatial_qc(self):
        fixture = self.manifest["fixtures"][0]
        fixture.update(source_kind="reviewed_count", quantity=2, zone_id=None)
        fixture.pop("anchor")
        self.manifest["fixtures"].pop()
        self.manifest["daylight_areas"] = []
        report = build_report(self.manifest)
        self.assertTrue(report["comcheck"]["ready_for_adapter_trial"])
        self.assertTrue(any("Reviewed count only" in item["message"] for item in report["lighting_qc"]["findings"]))
        self.assertEqual(2, report["comcheck"]["totals"]["quantity"])

    def test_duplicate_occurrence_is_rejected_across_repeated_views(self):
        duplicate = deepcopy(self.manifest["fixtures"][0])
        duplicate["id"] = "LP-3"
        self.manifest["fixtures"].append(duplicate)
        with self.assertRaisesRegex(ValueError, "Duplicate source fixture"):
            build_report(self.manifest)

    def test_fixture_cannot_be_assigned_to_zone_parent(self):
        self.manifest["fixtures"][0]["zone_id"] = "Z-OFFICE"
        with self.assertRaisesRegex(ValueError, "must reference a leaf"):
            build_report(self.manifest)

    def test_code_summary_requires_room_analysis_and_resolved_daylight(self):
        self.manifest["room_code_analysis"][0]["daylight_disposition"] = "unresolved"
        self.manifest["room_code_analysis"].pop()
        result = build_report(self.manifest)["comcheck"]
        self.assertFalse(result["ready_for_adapter_trial"])
        self.assertEqual({"RM-1", "RM-2"}, {item["record_id"] for item in result["blockers"]})

    def test_light_point_display_override_requires_review(self):
        self.manifest["fixtures"][0]["label"] = "L-CUSTOM"
        with self.assertRaisesRegex(ValueError, "display label differs"):
            build_report(self.manifest)
        self.manifest["fixtures"][0]["label_override_ref"] = "EXAMPLE-OWNER-DECISION"
        self.assertTrue(build_report(self.manifest)["comcheck"]["ready_for_adapter_trial"])

    def test_untyped_light_point_stays_in_room_inventory(self):
        self.manifest["fixtures"][0]["fixture_type_id"] = None
        report = build_report(self.manifest)
        self.assertEqual({"quantity": 2, "connected_watts": None}, report["lighting_qc"]["totals"])
        self.assertFalse(report["comcheck"]["ready_for_adapter_trial"])
        self.assertEqual(1, report["comcheck"]["assignments"][0]["quantity"])

    def test_track_lighting_requires_review(self):
        self.manifest["fixture_types"][0]["kind"] = "track"
        result = build_report(self.manifest)["comcheck"]
        self.assertFalse(result["ready_for_adapter_trial"])
        self.assertTrue(any("track-light" in item["message"] for item in result["blockers"]))

    def test_rooms_and_zones_can_be_reviewed_before_fixture_design(self):
        for field in ("fixture_types", "fixtures", "daylight_areas"):
            self.manifest[field] = []
        del self.manifest["comcheck"]
        self.manifest["spaces"][0]["fixture_coverage"] = "unknown"
        report = build_report(self.manifest)
        self.assertFalse(report["comcheck"]["ready_for_adapter_trial"])
        self.assertEqual(0, report["lighting_qc"]["totals"]["quantity"])
        self.assertEqual(3, len(report["lighting_qc"]["functional_zones"]))
        self.assertTrue(any("coverage review" in item["message"] for item in report["lighting_qc"]["findings"]))


if __name__ == "__main__":
    unittest.main()
