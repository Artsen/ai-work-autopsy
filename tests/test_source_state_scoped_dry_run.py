"""Only bounded synthetic fixtures and offline scoped-audit regression tests.

fixture_results is also read by the report generator; its inputs and observed
outcomes are serialized into the audit. Nothing here is a canonical source.
"""
import copy
import hashlib
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from tools import source_state_scoped_dry_run as audit
from tools.research_integrity import extract_yaml


FROZEN_REPORT_BLOBS = {
    "research/audits/DEC-0007-scoped-state-dry-run-v2.json": "313f56ad153724c256d3a4b6b4cbc8b99bdbf510",
    "research/audits/DEC-0007-scoped-state-dry-run-v2.md": "68be961658c846cabad0257aac9b9507a3686572",
}


def git_blob_sha_lf(path):
    """Git blob SHA for LF-normalized UTF-8 text; stable across checkout EOLs."""
    data = path.read_text(encoding="utf-8").replace("\r\n", "\n").encode("utf-8")
    return hashlib.sha1(f"blob {len(data)}\0".encode("ascii") + data).hexdigest()


def fixture_base():
    c = audit.empty_candidate()
    for tid, kind, rev in [("synthetic:work", "work", "work-r1"),
                           ("synthetic:v1", "source_object", "v1"),
                           ("synthetic:v2", "source_object", "v2")]:
        c["targets"].append({"id": tid, "kind": kind, "revision": audit.revision("fixture_revision", rev)})
    for tid, version, roles in [("synthetic:v1", "v1", ["primary", "retained"]),
                                 ("synthetic:v2", "v2", ["metadata", "comparison"])]:
        c["source_objects"].append({"object_id": tid, "roles": roles,
                                    "identity": {"version_identifier": version, "fingerprints": [], "locators": []},
                                    "mutability": {"state": "unknown", "basis": "unassessed"},
                                    "lifecycle_relations": {"superseded_by": []}})
    c["compatibility"] = {"legacy_status": "canonical", "authority": "none",
                          "pre_migration_record": audit.revision("fixture_revision", "work-r1")}
    return c


def add_evd(c, name="synthetic:EVD-1"):
    c["targets"].append({"id": name, "kind": "evidence", "source_id": "synthetic:work",
                         "revision": audit.revision("fixture_revision", name + "-r1")})


def fixture_results():
    results = []

    def record(name, expected, candidate, observed, passed):
        results.append({"id": name, "synthetic": True,
                        "fixture_receipt": {"file": "tests/test_source_state_scoped_dry_run.py", "function": "fixture_results", "case": name},
                        "expected": expected, "input": copy.deepcopy(candidate), "observed": observed, "passed": bool(passed)})

    c = fixture_base()
    errors = audit.validate(c)
    record("multi_object", "Distinct versions; multiple simultaneous roles allowed", c, errors,
           not errors and c["source_objects"][0]["identity"] != c["source_objects"][1]["identity"])

    c = fixture_base()
    rule = {"kind": "registered_evd_for_source", "source_id": "synthetic:work"}
    view = audit.make_view(c, rule)
    c["derived_views"] = [view]
    errors = audit.validate(c)
    record("zero_evd", "Empty set cannot create a valid derived review inventory", c, errors,
           errors == ["incomplete_or_stale_derived_view"] and not c["review_provenance"]["reviews"])

    c = fixture_base()
    add_evd(c)
    c["derived_views"] = [audit.make_view(c, rule)]
    initial = copy.deepcopy(c)
    before = audit.fresh(c["derived_views"][0], c)
    add_evd(c, "synthetic:EVD-2")
    after = audit.fresh(c["derived_views"][0], c)
    record("evd_set_changes", "Added EVD invalidates old exact-set summary", {"before": initial, "after": c},
           {"fresh_before": before, "fresh_after": after, "errors": audit.validate(c)},
           before and not after and "incomplete_or_stale_derived_view" in audit.validate(c))

    c = fixture_base()
    c["source_objects"][0]["mutability"] = {"state": "immutable", "basis": "synthetic immutable revision assertion"}
    c["source_objects"][0]["lifecycle_relations"]["superseded_by"] = [
        {"target_id": "synthetic:v2", "basis": "synthetic replacement receipt", "receipt": "synthetic:receipt:lifecycle"}]
    errors = audit.validate(c)
    record("immutable_superseded", "Immutable and superseded coexist with edge basis", c, errors, not errors)

    c = fixture_base()
    c["custody_assertions"] = [{"target_id": "synthetic:v1", "assertion": "retained", "basis": "synthetic intake record",
                                "asserted_at": "2026-01-01T00:00:00Z", "receipt": "synthetic:receipt:intake"}]
    errors = audit.validate(c)
    record("retained_no_fresh_check", "Retained assertion does not create an observation", c, errors,
           not errors and c["observations"] == [])

    c = fixture_base()
    for hour, state in enumerate(("available", "unavailable", "inconclusive")):
        c["observations"].append({"target_id": "synthetic:v1", "kind": "external_availability",
                                  "locator": "https://example.invalid/exact/v1", "method": "synthetic exact-target check",
                                  "result": state, "observed_at": f"2026-01-01T0{hour}:00:00Z"})
    errors = audit.validate(c)
    record("external_observations", "Available/unavailable/inconclusive retained as distinct timed observations", c, errors,
           not errors and len({o["result"] for o in c["observations"]}) == 3 and "current_availability" not in c)

    c = fixture_base()
    for tid, posture, terms in [("synthetic:v1", "redistribution_confirmed", "retain attribution"),
                                 ("synthetic:v2", "metadata_only", "no full text")]:
        c["rights_assessments"].append({"target_id": tid, "behavior": "public repository redistribution",
                                         "project_posture": posture, "conditions": terms, "exclusions": "other components",
                                         "basis": "synthetic scoped project assessment", "assessor_or_process": "synthetic human",
                                         "assessed_at": None})
    errors = audit.validate(c)
    record("component_rights", "Conflicting component postures/conditions coexist without whole-source clearance", c, errors,
           not errors and len(c["rights_assessments"]) == 2)

    c = fixture_base()
    c["work_kind"] = [{"target_id": "synthetic:work", "native_label": "paper"}]
    for n, label in enumerate(("preprint", "journal version")):
        mid = f"synthetic:manifestation:{n}"
        c["targets"].append({"id": mid, "kind": "manifestation", "revision": audit.revision("fixture_revision", f"m{n}")})
        c["publication_manifestations"].append({"manifestation_id": mid, "target_id": "synthetic:work",
                                                "form": "paper", "venue_or_body": f"synthetic issuer {n}",
                                                "maturity_label": label, "maturity_basis": "synthetic issuer label"})
    errors = audit.validate(c)
    record("multiple_publications", "One work has two named manifestations/maturity labels", c, errors,
           not errors and len(c["publication_manifestations"]) == 2)

    c = fixture_base()
    c["targets"].append({"id": "synthetic:discovery", "kind": "process", "revision": audit.revision("fixture_revision", "process-r1")})
    c["source_objects"][0]["roles"] = ["citation-mismatch-evidence"]
    c["source_objects"][1]["roles"] = ["primary", "corrected_current"]
    c["historical_correspondence"] = [{"target_process": "synthetic:discovery", "status": "mismatch",
                                       "basis": "synthetic wrong URL returned wrong work; explicit correction",
                                       "source_object_ids": ["synthetic:v1"], "target_object_ids": ["synthetic:v2"]}]
    errors = audit.validate(c)
    record("historical_correction", "Wrong-work evidence and corrected object remain distinct; no source exclusion", c, errors,
           not errors and not c["source_disposition"]["assessments"] and not c["source_objects"][0]["lifecycle_relations"]["superseded_by"])

    c = fixture_base()
    c["compatibility"]["legacy_status"] = "rejected"
    before = copy.deepcopy(c)
    c["source_disposition"]["assessments"] = [{"target_id": "synthetic:work", "use": "evidence_selection",
                                               "state": "excluded", "basis": "synthetic explicit narrow exclusion receipt",
                                               "receipt": "synthetic:receipt:exclude"}]
    axes = ("review_provenance", "rights_assessments", "observations", "publication_manifestations", "source_objects")
    errors = audit.validate(c)
    record("narrow_exclusion", "Explicit declared-use exclusion leaves every other axis unchanged", c, errors,
           not errors and all(c[k] == before[k] for k in axes))

    c = fixture_base()
    add_evd(c)
    c["derived_views"] = [audit.make_view(c, rule)]
    initial = copy.deepcopy(c)
    before = audit.fresh(c["derived_views"][0], c)
    c["targets"][-1]["revision"]["value"] = "changed-representation-or-record"
    errors = audit.validate(c)
    record("dependency_revision_changes", "Changed dependency revision invalidates view even with unchanged membership", {"before": initial, "after": c}, errors,
           before and not audit.fresh(c["derived_views"][0], c) and errors == ["incomplete_or_stale_derived_view"])

    c = fixture_base()
    c["targets"].append(copy.deepcopy(c["targets"][0]))
    c["targets"][1]["revision"] = ["ambiguous", "hash", "bag"]
    c["rights_assessments"] = [{"target_id": "synthetic:missing", "behavior": "redistribution", "project_posture": "unclear",
                                 "basis": "synthetic", "assessor_or_process": "synthetic"}]
    errors = audit.validate(c)
    record("dangling_ambiguous", "Reject duplicate target IDs, ambiguous revisions and dangling scope", c, errors,
           errors == ["ambiguous_target_revision", "duplicate_or_empty_target_id", "unresolvable_target"])
    return results


class ScopedDryRunTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit.build_report()
        cls.rows = {r["id"]: r for r in cls.report["records"]}
        cls.frozen = json.loads((audit.ROOT / (audit.REPORT + ".json")).read_text(encoding="utf-8"))
        cls.frozen_rows = {r["id"]: r for r in cls.frozen["records"]}

    def test_original_source_classes_and_counts_remain_frozen(self):
        self.assertEqual(len(self.frozen_rows), 77)
        self.assertEqual(self.frozen["source_count"], 77)
        self.assertTrue(self.frozen["first_audit"]["same_source_ids"])
        self.assertEqual(sum(self.frozen["mapping_class_totals"].values()), 77)
        self.assertEqual(self.frozen["mapping_class_totals"], {audit.M: 0, audit.U: 28, audit.A: 49})
        for r in self.frozen_rows.values():
            self.assertEqual(r["mapping_class"], max((a["class"] for a in r["assertions"]), key=audit.CLASSES.index))
            self.assertTrue(all(a["receipts"] and a["rule"] for a in r["assertions"]))
        self.assertGreaterEqual(self.report["source_count"], self.frozen["source_count"])
        self.assertTrue(set(self.frozen_rows).issubset(self.rows))

    def test_12_bounded_fixtures(self):
        cases = fixture_results()
        self.assertEqual(len(cases), 12)
        self.assertEqual(len({f["id"] for f in cases}), 12)
        for f in cases:
            with self.subTest(fixture=f["id"]):
                self.assertTrue(f["synthetic"])
                self.assertTrue(f["passed"], f["observed"])

    def test_every_live_receipt_and_input_fingerprint(self):
        cache = {}
        for file, fp in self.report["input_sha256_lf_utf8"].items():
            self.assertEqual(audit.file_digest(audit.ROOT / file), fp)
        for row in self.rows.values():
            for assertion in row["assertions"]:
                exists, value = audit.resolve(row["candidate_using_proposals"], assertion["path"])
                self.assertEqual(exists, assertion["class"] == audit.M)
                self.assertEqual(audit.digest(value), assertion["value_sha256"])
            receipts = [r for a in row["assertions"] for r in a["receipts"]]
            receipts += [r["receipt"] for r in row["round_trip"]]
            for r in receipts:
                if r["file"] not in cache:
                    path = audit.ROOT / r["file"]
                    cache[r["file"]] = json.loads(path.read_text(encoding="utf-8")) if path.suffix == ".json" else extract_yaml(path)
                self.assertEqual(r, audit.receipt(r["file"], cache[r["file"]], r["pointer"]))

    def test_all_live_source_leaves_accounted_exactly_once(self):
        for row in self.rows.values():
            s = extract_yaml(audit.ROOT / row["file"])
            pointers = [r["receipt"]["pointer"] for r in row["round_trip"]]
            self.assertEqual(sorted(pointers), sorted(audit.leaves(s)))
            self.assertEqual(len(set(pointers)), len(pointers))
            self.assertEqual(row["round_trip_leaf_count"], len(pointers))
            statuses = [r for r in row["round_trip"] if r["receipt"]["pointer"] == "/status"]
            self.assertEqual(statuses[0]["category"], "compatibility_history")
            self.assertTrue(all(r["category"] == audit.A for r in row["round_trip"] if r["receipt"]["pointer"].startswith("/redistribution/")))

    def test_live_corpus_structural_checks_and_distinct_scopes(self):
        self.assertTrue(self.report["structural_checks"]["global_unique_target_ids"])
        self.assertEqual(self.report["structural_checks"]["record_errors"], {})
        for row in self.rows.values():
            c = row["candidate_using_proposals"]
            self.assertEqual(audit.validate(c), [])
            self.assertEqual(c["observations"], [])
            self.assertEqual(c["rights_assessments"], [])
            self.assertEqual(c["source_disposition"]["assessments"], [])
            self.assertEqual(c["compatibility"]["authority"], "none")
            self.assertTrue(all(r["target"]["kind"] == "evidence_set" and r["authority"] == "receipt_reference_only"
                                for r in c["review_provenance"]["reviews"]))

    def test_no_vacuous_or_cross_scope_review(self):
        zero = self.rows["dr-0002-agent-tracing-repo"]["candidate_using_proposals"]
        self.assertEqual(zero["review_provenance"]["reviews"], [])
        self.assertEqual(zero["derived_views"], [])
        soda = self.rows["dr-0002-sodamem-paper"]["candidate_using_proposals"]
        self.assertEqual({d["target_id"] for d in soda["derived_views"][0]["dependencies"]},
                         {"EVD-0055", "EVD-0056", "EVD-0057", "EVD-0099"})
        for r in soda["review_provenance"]["reviews"]:
            self.assertEqual(len(r["target"]["ids"]), 1)
            self.assertNotIn("source_review_status", r)

    def test_corrections_never_select_wrong_work_or_exclude_corrected(self):
        for sid in ("dr-0002-agenttrace", "dr-0002-agent-sentry"):
            c = self.rows[sid]["candidate_using_proposals"]
            history = [h for h in c["historical_correspondence"] if h["status"] == "mismatch"]
            self.assertEqual(len(history), 1)
            self.assertTrue(set(history[0]["source_object_ids"]).isdisjoint(history[0]["target_object_ids"]))
            wrong = {o["object_id"] for o in c["source_objects"] if "citation-mismatch-evidence" in o["roles"]}
            self.assertEqual(wrong, set(history[0]["source_object_ids"]))
            self.assertTrue(all("recorded_selected_representation" not in o["roles"] for o in c["source_objects"] if o["object_id"] in wrong))
            self.assertEqual(c["source_disposition"]["assessments"], [])

    def test_no_legacy_url_or_sha_authority(self):
        for status in ("candidate", "reviewed", "canonical", "rejected"):
            source = {"id": "synthetic", "status": status, "type": "paper",
                      "provenance": {"sha256": "a" * 64, "canonical_url": "https://example.invalid/", "license": "CC BY"}}
            row = audit.map_source("synthetic.md", source, [], {"synthetic.md": "b" * 64})
            c = row["candidate_using_proposals"]
            for field in ("source_objects", "observations", "custody_assertions", "rights_assessments", "publication_manifestations", "derived_views"):
                self.assertEqual(c[field], [])
            self.assertEqual(c["review_provenance"]["reviews"], [])
            self.assertEqual(c["source_disposition"]["assessments"], [])

    def test_adversarial_structural_mutations(self):
        fixtures = {f["id"]: f for f in fixture_results()}
        cases = []
        c = fixture_base()
        c["current_availability"] = "available"
        cases.append((c, "timeless_current_state"))
        c = fixture_base()
        c["legacy_authority"] = "reviewed"
        cases.append((c, "forbidden_authority_inference"))
        c = fixture_base()
        c["source_objects"][0]["mutability"]["state"] = "superseded"
        cases.append((c, "mutability_lifecycle_collapse"))
        c = copy.deepcopy(fixtures["immutable_superseded"]["input"])
        del c["source_objects"][0]["lifecycle_relations"]["superseded_by"][0]["basis"]
        cases.append((c, "lifecycle_basis_required"))
        c = copy.deepcopy(fixtures["external_observations"]["input"])
        del c["observations"][0]["observed_at"]
        cases.append((c, "timed_exact_observation_required"))
        c = copy.deepcopy(fixtures["component_rights"]["input"])
        del c["rights_assessments"][0]["behavior"]
        cases.append((c, "scoped_rights_required"))
        c = copy.deepcopy(fixtures["narrow_exclusion"]["input"])
        c["source_disposition"]["assessments"][0]["quality"] = "poor"
        cases.append((c, "disposition_cross_axis_entailment"))
        c = copy.deepcopy(fixtures["evd_set_changes"]["input"]["before"])
        del c["derived_views"][0]["consumer_contract"]
        cases.append((c, "incomplete_or_stale_derived_view"))
        c = copy.deepcopy(self.rows["dr-0002-sodamem-paper"]["candidate_using_proposals"])
        c["review_provenance"]["reviews"][0]["target"]["ids"] = ["missing"]
        cases.append((c, "unresolvable_target"))
        for c, error in cases:
            with self.subTest(error=error):
                self.assertIn(error, audit.validate(c))

    def test_proposals_reported_not_silently_adopted(self):
        self.assertEqual(self.frozen["serialization_only_changes_proposed"], ["S1", "S2", "S3", "S4"])
        self.assertEqual(len(self.frozen["normative_distinctions_not_safely_representable_in_unextended_candidate"]), 4)
        self.assertTrue(self.frozen["no_canonical_migration"])
        self.assertTrue(self.frozen["no_policy_adjudication"])

    def test_unextended_serialization_gaps_are_rejected(self):
        fixtures = {f["id"]: f for f in fixture_results()}
        c = fixture_base()
        c.pop("targets")
        self.assertIn("unresolvable_target", audit.validate(c))
        c = copy.deepcopy(fixtures["immutable_superseded"]["input"])
        c["source_objects"][0]["lifecycle_relations"]["superseded_by"] = ["synthetic:v2"]
        self.assertIn("lifecycle_basis_required", audit.validate(c))
        c = copy.deepcopy(fixtures["narrow_exclusion"]["input"])
        del c["source_disposition"]["assessments"][0]["target_id"]
        self.assertIn("unresolvable_target", audit.validate(c))
        c = copy.deepcopy(fixtures["evd_set_changes"]["input"]["before"])
        view = c["derived_views"][0]
        view["dependency_ids"] = [d["target_id"] for d in view.pop("dependencies")]
        view["dependency_fingerprints"] = ["unpaired"]
        self.assertIn("incomplete_or_stale_derived_view", audit.validate(c))

    def test_recompute_and_removed_member_invalidate(self):
        c = fixture_base()
        add_evd(c)
        add_evd(c, "synthetic:EVD-2")
        rule = {"kind": "registered_evd_for_source", "source_id": "synthetic:work"}
        view = audit.make_view(c, rule)
        c["targets"].pop()
        self.assertFalse(audit.fresh(view, c))
        self.assertTrue(audit.fresh(audit.make_view(c, rule), c))

    def test_custody_policy_absence_and_assessed_unclear_are_distinct(self):
        c = fixture_base()
        c["custody_assertions"] = [{"target_id": "synthetic:v1", "assertion": "not_retained_by_policy",
                                    "basis": "synthetic policy receipt", "receipt": "synthetic:policy", "asserted_at": None}]
        c["observations"] = [{"target_id": "synthetic:v1", "kind": "physical_verification", "locator": "synthetic:exact-file",
                              "method": "synthetic file check", "result": "absent", "observed_at": "2026-01-01T00:00:00Z"}]
        self.assertEqual(audit.validate(c), [])
        self.assertEqual(c["rights_assessments"], [])
        c["rights_assessments"] = [{"target_id": "synthetic:v1", "behavior": "redistribution", "project_posture": "unclear",
                                     "basis": "synthetic uncertainty encountered", "assessor_or_process": "synthetic assessor"}]
        self.assertEqual(audit.validate(c), [])

    def test_deterministic_no_writes_network_or_private_reads(self):
        original_open = Path.open
        allowed = set(self.report["input_sha256_lf_utf8"])

        def checked_open(path, *args, **kwargs):
            mode = args[0] if args else kwargs.get("mode", "r")
            self.assertFalse(any(c in mode for c in "wax+"))
            self.assertIn(path.resolve().relative_to(audit.ROOT).as_posix(), allowed)
            return original_open(path, *args, **kwargs)

        with patch.object(Path, "open", checked_open), \
                patch.object(Path, "write_text", side_effect=AssertionError("write")), \
                patch.object(Path, "write_bytes", side_effect=AssertionError("write")), \
                patch("socket.socket.connect", side_effect=AssertionError("network")):
            self.assertEqual(audit.build_report(), self.report)

    def test_committed_reports_are_frozen_historical_receipts(self):
        frozen = json.loads((audit.ROOT / (audit.REPORT + ".json")).read_text(encoding="utf-8"))
        self.assertEqual(frozen["baseline_commit"], audit.BASE)
        self.assertEqual(frozen["source_count"], 77)
        self.assertEqual(frozen["mapping_class_totals"], {audit.M: 0, audit.U: 28, audit.A: 49})
        self.assertEqual(frozen["serialization_only_changes_proposed"], ["S1", "S2", "S3", "S4"])
        for file, expected_blob in FROZEN_REPORT_BLOBS.items():
            self.assertEqual(git_blob_sha_lf(audit.ROOT / file), expected_blob)


if __name__ == "__main__":
    unittest.main()
