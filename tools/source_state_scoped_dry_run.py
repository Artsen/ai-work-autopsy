"""Frozen-spec scoped simulation: tracked metadata in, audit text out; no writes.

This is neither a migrator nor a Research Integrity rule. The explicitly named
serialization proposals below are tested, not adopted. No semantic adjudication.
"""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re
import runpy
import sys

try:
    from .research_integrity import extract_yaml
except ImportError:
    from research_integrity import extract_yaml

ROOT = Path(__file__).resolve().parents[1]
BASE = "39c5389b0532f0cf5556bbcce80caab8e6e15bed"
REPORT = "research/audits/DEC-0007-scoped-state-dry-run-v2"
REVIEW = "reviews/REV-0013-dec-0007-scoped-state-review/"
CW = "research/DR-0002-source-crosswalk.json"
CLASSES = ("mechanical", "unresolved_or_unassessed", "requires_new_adjudication")
M, U, A = CLASSES
PROPOSALS = [
    {"id": "S1", "distinction": "Exact typed targets, representation/revision binding, canonical receipt ownership, work kind and compatibility history lack a complete serialization contract in the illustrated YAML.",
     "proposal": "Use an audit target registry (source record/work, object, EVD, process, manifestation), typed revision/fingerprint tuples, canonical receipt references, separate work_kind, and fingerprint-bound non-authoritative compatibility data. Resolve every target; do not turn an EVD receipt into an object review.",
     "fixtures": ["multi_object", "zero_evd", "multiple_publications", "historical_correction", "dangling_ambiguous"]},
    {"id": "S2", "distinction": "Bare superseded_by IDs cannot preserve the basis/provenance of a lifecycle assertion.",
     "proposal": "Serialize lifecycle edges as target_id plus basis and receipt, separately from object mutability.",
     "fixtures": ["immutable_superseded"]},
    {"id": "S3", "distinction": "A disposition use/state without a target cannot unambiguously bind an exclusion to a declared source/object scope.",
     "proposal": "Add explicit target_id to each disposition assessment; keep use, state, basis, receipt, and no cross-axis entailments.",
     "fixtures": ["narrow_exclusion"]},
    {"id": "S4", "distinction": "Parallel dependency ID/fingerprint lists and a predicate alone do not specify revision pairing, noncanonical authority or the named consumer contract.",
     "proposal": "Serialize derived dependencies as paired target_id/revision entries; include authority=noncanonical and consumer_contract. Keep exact target-set rule and derivation ID/version; compute freshness by reselecting the set and comparing all dependency revisions.",
     "fixtures": ["evd_set_changes", "dependency_revision_changes"]},
]


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                     separators=(",", ":"), default=str).encode("utf-8")).hexdigest()


def file_digest(path):
    """UTF-8 text with universal-newline decoding: stable Windows/Linux receipts."""
    return hashlib.sha256(path.read_text(encoding="utf-8").encode("utf-8")).hexdigest()


def escape(key):
    return str(key).replace("~", "~0").replace("/", "~1")


def resolve(data, pointer):
    if not pointer:
        return True, data
    for key in pointer[1:].split("/"):
        key = key.replace("~1", "/").replace("~0", "~")
        if isinstance(data, dict) and key in data:
            data = data[key]
        elif isinstance(data, list) and key.isdigit() and int(key) < len(data):
            data = data[int(key)]
        else:
            return False, None
    return True, data


def leaves(data, path=""):
    if isinstance(data, (dict, list)) and data:
        for key, value in (data.items() if isinstance(data, dict) else enumerate(data)):
            yield from leaves(value, path + "/" + escape(key))
    else:
        yield path


def receipt(file, data, pointer):
    exists, value = resolve(data, pointer)
    return {"file": file, "pointer": pointer, "exists": exists,
            "value_sha256": digest(value) if exists else None}


def revision(kind, value):
    return {"kind": kind, "value": value}


def empty_candidate():
    return {"targets": [], "source_objects": [], "work_kind": [],
            "review_provenance": {"reviews": []}, "custody_assertions": [],
            "observations": [], "publication_manifestations": [], "rights_assessments": [],
            "historical_correspondence": [], "source_disposition": {"assessments": []},
            "derived_views": []}


def target_ids_for_rule(candidate, rule):
    """Only two bounded audit selectors, not a general-purpose policy language."""
    if rule.get("kind") == "explicit_ids":
        return sorted(rule.get("ids", []))
    if rule.get("kind") == "registered_evd_for_source":
        return sorted(t["id"] for t in candidate["targets"]
                      if t["kind"] == "evidence" and t.get("source_id") == rule.get("source_id"))
    raise ValueError("unknown target-set rule")


def fresh(view, candidate):
    index = {t["id"]: t for t in candidate["targets"]}
    try:
        selected = target_ids_for_rule(candidate, view["target_set_rule"])
        deps = view["dependencies"]
        return (bool(selected) and sorted(d["target_id"] for d in deps) == selected
                and len({d["target_id"] for d in deps}) == len(deps)
                and all(d["target_id"] in index and d["revision"] == index[d["target_id"]]["revision"] for d in deps))
    except (KeyError, ValueError, TypeError):
        return False


def make_view(candidate, rule):
    index = {t["id"]: t for t in candidate["targets"]}
    return {"predicate": "registered_EVD_receipts_inventory", "authority": "noncanonical",
            "consumer_contract": "Audit display of exact EVD membership/receipts only; never source review, truth, support, quality or independence.",
            "target_set_rule": rule, "dependencies": [
                {"target_id": tid, "revision": dict(index[tid]["revision"])}
                for tid in target_ids_for_rule(candidate, rule)],
            "derivation_id": "scoped-dry-run-evd-inventory", "derivation_version": "1",
            "computed_at": None, "as_of": "recorded input fingerprints, not wall-clock availability"}


def validate(candidate):
    """Bounded structural checks only. Unknown slots live outside asserted values."""
    errors = []
    targets = candidate.get("targets", [])
    ids = [t.get("id") for t in targets]
    index = {t.get("id"): t for t in targets}

    def fail(code):
        errors.append(code)

    def ref(tid):
        if not tid or tid not in index:
            fail("unresolvable_target")

    def exact_revision(value):
        return (isinstance(value, dict) and value.get("kind") in
                {"record_lf_utf8_sha256", "representation_sha256", "git_commit", "fixture_revision"}
                and isinstance(value.get("value"), str) and bool(value["value"])
                and (value["kind"] == "fixture_revision" or bool(re.fullmatch(
                    r"[0-9a-f]{40}" if value["kind"] == "git_commit" else r"[0-9a-f]{64}", value["value"]))))

    if len(ids) != len(set(ids)) or any(not i for i in ids):
        fail("duplicate_or_empty_target_id")
    for t in targets:
        if not t.get("kind") or not exact_revision(t.get("revision")):
            fail("ambiguous_target_revision")
    for row in candidate.get("work_kind", []):
        ref(row.get("target_id"))
    for obj in candidate.get("source_objects", []):
        ref(obj.get("object_id"))
        if not isinstance(obj.get("roles"), list) or not obj["roles"]:
            fail("object_roles_required")
        for fp in obj.get("identity", {}).get("fingerprints", []):
            if not exact_revision(fp) or fp["kind"] != "representation_sha256":
                fail("ambiguous_object_fingerprint")
            elif obj.get("object_id") in index and fp != index[obj["object_id"]]["revision"]:
                fail("object_fingerprint_target_mismatch")
        commit = obj.get("identity", {}).get("immutable_commit")
        if commit and not re.fullmatch(r"[a-f0-9]{40}", commit):
            fail("ambiguous_commit")
        mut = obj.get("mutability", {})
        if mut.get("state") not in {"immutable", "mutable", "unknown"}:
            fail("mutability_lifecycle_collapse")
        if mut.get("state") != "unknown" and not mut.get("basis"):
            fail("mutability_basis_required")
        for edge in obj.get("lifecycle_relations", {}).get("superseded_by", []):
            if not isinstance(edge, dict):
                fail("lifecycle_basis_required")
                continue
            ref(edge.get("target_id"))
            if not edge.get("basis") or not edge.get("receipt"):
                fail("lifecycle_basis_required")
    for row in candidate.get("review_provenance", {}).get("reviews", []):
        target = row.get("target", {})
        tids = target.get("ids", [])
        if not tids:
            fail("empty_review_target")
        for tid in tids:
            ref(tid)
        for tid in row.get("source_representation_matches", []):
            ref(tid)
            if index.get(tid, {}).get("kind") != "source_object":
                fail("review_scope_mismatch")
        if (len(tids) != len(target.get("revisions", [])) or
                any(tid in index and rev != index[tid]["revision"]
                    for tid, rev in zip(tids, target.get("revisions", [])))):
            fail("review_revision_mismatch")
        if not row.get("canonical_receipt") or row.get("authority") != "receipt_reference_only":
            fail("review_owner_required")
        if target.get("kind") == "evidence_set" and any(index.get(t, {}).get("kind") != "evidence" for t in tids):
            fail("review_scope_mismatch")
    for name in ("custody_assertions", "observations", "rights_assessments", "publication_manifestations"):
        for row in candidate.get(name, []):
            ref(row.get("target_id"))
            if name == "custody_assertions" and (not row.get("basis") or not row.get("receipt") or row.get("assertion") not in {"retained", "not_retained_by_policy", "unknown"}):
                fail("custody_basis_required")
            if name == "observations":
                allowed = {"physical_verification": {"present", "absent", "inconclusive"},
                           "external_availability": {"available", "unavailable", "inconclusive"}}
                if (row.get("result") not in allowed.get(row.get("kind"), set()) or
                        not all(row.get(k) for k in ("locator", "method", "observed_at"))):
                    fail("timed_exact_observation_required")
                try:
                    timestamp = datetime.fromisoformat(row.get("observed_at", "").replace("Z", "+00:00"))
                    if timestamp.tzinfo is None:
                        fail("timed_exact_observation_required")
                except (ValueError, TypeError, AttributeError):
                    fail("timed_exact_observation_required")
            if name == "rights_assessments" and (not all(row.get(k) for k in ("behavior", "basis", "assessor_or_process")) or
                    row.get("project_posture") not in {"redistribution_confirmed", "limited_excerpt_only", "metadata_only", "unclear"}):
                fail("scoped_rights_required")
            if name == "publication_manifestations":
                ref(row.get("manifestation_id"))
                if index.get(row.get("manifestation_id"), {}).get("kind") != "manifestation":
                    fail("publication_scope_mismatch")
                if not row.get("form") or (row.get("maturity_label") and not row.get("maturity_basis")):
                    fail("publication_basis_required")
    for row in candidate.get("historical_correspondence", []):
        ref(row.get("target_process"))
        if index.get(row.get("target_process"), {}).get("kind") != "process":
            fail("correspondence_scope_mismatch")
        for tid in row.get("source_object_ids", []) + row.get("target_object_ids", []):
            ref(tid)
            if index.get(tid, {}).get("kind") != "source_object":
                fail("correspondence_scope_mismatch")
        if not row.get("basis") or row.get("status") not in {"exact", "version_correspondence_only", "unresolved", "mismatch"}:
            fail("correspondence_basis_required")
        if row.get("status") != "unresolved" and (not row.get("source_object_ids") or not row.get("target_object_ids")):
            fail("correspondence_targets_required")
    for row in candidate.get("source_disposition", {}).get("assessments", []):
        ref(row.get("target_id"))
        if not all(row.get(k) for k in ("use", "basis", "receipt")) or row.get("state") not in {"eligible", "excluded", "unassessed"}:
            fail("narrow_disposition_required")
        if set(row) - {"target_id", "use", "state", "basis", "receipt"}:
            fail("disposition_cross_axis_entailment")
    for view in candidate.get("derived_views", []):
        if (view.get("authority") != "noncanonical" or not all(view.get(k) for k in
                ("consumer_contract", "predicate", "derivation_id", "derivation_version", "target_set_rule")) or
                not fresh(view, candidate)):
            fail("incomplete_or_stale_derived_view")
    if "current_availability" in candidate or "current_custody" in candidate:
        fail("timeless_current_state")
    if candidate.get("compatibility", {}).get("authority", "none") != "none":
        fail("forbidden_authority_inference")
    if any(k in candidate for k in ("legacy_authority", "review_status", "truth", "support", "quality", "independent", "legal_clearance")):
        fail("forbidden_authority_inference")
    return sorted(set(errors))


def map_source(file, source, evidence, file_hashes, crosswalk=None, cross_index=None):
    """Mechanical rules are local and receipt-bound; no prose-to-scope guessing."""
    candidate = empty_candidate()
    assertions = []
    sid = source["id"]
    srid = sid + ":record"
    docs = {file: source, **{p: e for p, e in evidence}}
    if crosswalk is not None:
        docs[CW] = crosswalk

    def refs(*paths):
        return [receipt(file, source, p) for p in paths]

    def add(path, value, classification, rule, receipts):
        assertions.append({"path": path, "class": classification, "value_sha256": digest(value),
                           "rule": rule, "receipts": receipts})

    def append(group, value, rule, receipts):
        candidate[group].append(value)
        add("/" + group + "/" + str(len(candidate[group]) - 1), value, M, rule, receipts)

    record_revision = revision("record_lf_utf8_sha256", file_hashes[file])
    append("targets", {"id": srid, "kind": "source_record", "revision": record_revision},
           "Audit namespace from exact source ID; revision is the complete pre-migration record, not upstream bytes.", refs("/id"))
    candidate["compatibility"] = {"legacy_status": source.get("status"), "pre_migration_record": record_revision, "authority": "none"}
    add("/compatibility", candidate["compatibility"], M, "Preserve legacy state only; never a new predicate input.", refs("/status"))
    append("work_kind", {"target_id": srid, "native_label": source.get("type"), "issuer": "source record"},
           "Copy source-native work kind without inferring publication maturity.", refs("/type"))
    if cross_index is not None:
        ptr = f"/records/{cross_index}/conceptual_identity/source_type"
        append("work_kind", {"target_id": srid, "native_label": resolve(crosswalk, ptr)[1], "issuer": "DR-0002 crosswalk"},
               "Preserve separately attributed work-kind label; no precedence normalization.", [receipt(CW, crosswalk, ptr)])

    objmeta = source.get("reviewed_object", {})
    primary = objmeta.get("acquisition_primary_sha256")
    selected = objmeta.get("reviewed_representation_sha256", [])
    objects = {}
    for i, artifact in enumerate(source.get("artifact_manifest", [])):
        fp = artifact["sha256"]
        # Occurrence IDs avoid conflating same bytes in different roles/locators.
        oid = sid + f":artifact:{i}"
        objects.setdefault(fp, []).append(oid)
        append("targets", {"id": oid, "kind": "source_object", "revision": revision("representation_sha256", fp)},
               "One target per explicit inventoried artifact occurrence; SHA identifies representation, not mutability.", refs(f"/artifact_manifest/{i}"))
        roles = [artifact["role"]]
        if fp in selected:
            roles.append("recorded_selected_representation")
        identity = {"version_identifier": None, "fingerprints": [revision("representation_sha256", fp)],
                    "immutable_commit": None, "locators": [artifact["final_url"]] if artifact.get("final_url") else []}
        if fp == primary:
            identity["version_identifier"] = objmeta.get("version")
        append("source_objects", {"object_id": oid, "roles": roles, "identity": identity,
                                  "mutability": {"state": "unknown", "basis": "Upstream stability not established by a local SHA."},
                                  "lifecycle_relations": {"superseded_by": []}},
               "Copy manifest role/locator/SHA; selected role requires exact hash membership. Attach reviewed version only to explicit acquisition-primary match, not the whole bundle.",
               refs(f"/artifact_manifest/{i}", "/reviewed_object/acquisition_primary_sha256", "/reviewed_object/version", "/reviewed_object/reviewed_representation_sha256"))
    for i, item in enumerate(objmeta.get("repository_file_fingerprints", [])):
        oid = sid + f":repository-file:{i}"
        objects.setdefault(item["sha256"], []).append(oid)
        append("targets", {"id": oid, "kind": "source_object", "revision": revision("representation_sha256", item["sha256"])},
               "A selected file is distinct from its acquisition archive; explicit path/commit selects its revision.", refs(f"/reviewed_object/repository_file_fingerprints/{i}"))
        append("source_objects", {"object_id": oid, "roles": ["repository_file"] + (["recorded_selected_representation"] if item["sha256"] in selected else []),
               "identity": {"version_identifier": item["commit"], "repository_path": item["file"],
                            "fingerprints": [revision("representation_sha256", item["sha256"])], "immutable_commit": item["commit"], "locators": []},
               "mutability": {"state": "immutable", "basis": "Exact tracked repository file/commit identity; not the moving repository branch."},
               "lifecycle_relations": {"superseded_by": []}},
               "Copy explicit file/commit/SHA binding; immutable addresses this committed revision only.", refs(f"/reviewed_object/repository_file_fingerprints/{i}", "/reviewed_object/reviewed_representation_sha256"))
    if not objects:
        add("/unresolved/source_objects", None, U, "No inventoried exact representation target; preserve archive/version/URL prose by receipt, not invented object bytes.", refs("/provenance", "/reviewed_object", "/artifact_manifest"))
    add("/unresolved/mutability_and_lifecycle", None, U,
        "No general upstream mutability or target-bound lifecycle receipt. File/commit assertions above are the bounded exception; absence of edges does not assert never superseded.", refs("/reviewed_object", "/provenance/source_version", "/notes"))

    provenance = source.get("provenance", {})
    if provenance.get("artifact_status") == "archived" and "retained locally" in provenance.get("local_archive", ""):
        for oid in [t["id"] for t in candidate["targets"] if t["kind"] == "source_object"]:
            append("custody_assertions", {"target_id": oid, "assertion": "retained", "basis": provenance["local_archive"],
                   "asserted_at": None, "receipt": refs("/provenance/local_archive", "/provenance/artifact_status", "/intake/artifact")},
                   "Recorded corpus retention/inventory assertion applied to its enumerated artifacts; no fresh physical check and no invented assertion time.", refs("/provenance/local_archive", "/provenance/artifact_status", "/intake/artifact"))
    else:
        add("/unresolved/custody", None, U, "Legacy archive prose does not bind a controlled retained object at an exact representation scope.", refs("/provenance/local_archive", "/provenance/artifact_status"))
    add("/unresolved/observations", None, U, "No fresh physical/external check executed. Retrieval times and URLs are not current exact-artifact availability observations; historical check lacks per-target observation time/method.", refs("/artifact_manifest", "/provenance/retrieved_at", "/intake/artifact"))

    for ep, evd in evidence:
        tid = evd["id"]
        erev = revision("record_lf_utf8_sha256", file_hashes[ep])
        append("targets", {"id": tid, "kind": "evidence", "source_id": sid, "revision": erev},
               "Exact current EVD record and explicit source_id link, not source-level review.", [receipt(ep, evd, "/id"), receipt(ep, evd, "/source_id")])
        for j, review in enumerate(evd.get("reviews", [])):
            ref = receipt(ep, evd, f"/reviews/{j}")
            row = {"target": {"kind": "evidence_set", "ids": [tid], "revisions": [erev]},
                   "authority": "receipt_reference_only", "canonical_receipt": ref,
                   "source_representation_matches": objects.get(review.get("source_fingerprint"), [])}
            candidate["review_provenance"]["reviews"].append(row)
            add("/review_provenance/reviews/" + str(len(candidate["review_provenance"]["reviews"]) - 1), row, M,
                "Reference the EVD-owned event exactly; actor/model/result/time stay at that canonical receipt. Matching source hashes are provenance links, never reviewed-object authority or independence.", [ref, receipt(ep, evd, "/source_fingerprint")])
        if not evd.get("reviews"):
            add("/unresolved/review/" + tid, None, U, "EVD status is not a review event; no event reconstructed.", [receipt(ep, evd, "/reviews"), receipt(ep, evd, "/status")])
    if evidence:
        view = make_view(candidate, {"kind": "registered_evd_for_source", "source_id": sid})
        append("derived_views", view, "Exact current EVD set inventory only; dependency records bind all their review receipts. Any membership or file-revision change invalidates it.",
               [receipt(ep, e, "/source_id") for ep, e in evidence])
    add("/unresolved/source_review", None, U, "No source/object review inferred from EVD events, primary_source_checked, legacy state or empty EVD set.", refs("/review_provenance"))

    rights = source.get("redistribution")
    add("/unresolved/rights_assessments", None, A if rights else U,
        "Existing project posture and full terms remain canonical receipts. Binding prose scope/conditions to exact component IDs and declared behavior needs adjudication; no blanket assessment created." if rights else
        "License prose alone is not a scoped project rights assessment; absence remains unassessed, not assessed-unclear.", refs("/redistribution", "/provenance/license"))
    add("/unresolved/publication_manifestations", None,
        A if "No local Project Source; final" in provenance.get("local_archive", "") else U,
        "Preserve native date/type/version/license/notes. No deterministic rule chooses a reviewed manifestation or turns hosting/DOI/work kind into maturity; selecting among final/author alternatives requires adjudication.",
        refs("/published", "/type", "/provenance/source_version", "/provenance/local_archive", "/provenance/license", "/notes"))
    add("/unresolved/disposition", None, A if source.get("status") == "rejected" else U,
        "No explicit target-bound declared-use exclusion receipt. Legacy state is compatibility only; even rejected would require its narrow meaning to be established.", refs("/status"))

    if objmeta.get("historical_dr_exact_artifact_match"):
        pid = sid + ":DR-0002-correspondence-receipt"
        append("targets", {"id": pid, "kind": "process", "revision": record_revision},
               "Identify the recorded DR correspondence assertion, not unknown historical bytes.", refs("/reviewed_object/historical_dr_exact_artifact_match"))
        append("historical_correspondence", {"target_process": pid, "status": "unresolved", "basis": objmeta["historical_dr_exact_artifact_match"],
               "source_object_ids": [], "target_object_ids": []},
               "Explicit unresolved correspondence retains absent historical targets; empty IDs make no identity claim.", refs("/reviewed_object/historical_dr_exact_artifact_match"))
    correction = source.get("citation_correction")
    if correction:
        pid = sid + ":citation-correction"
        append("targets", {"id": pid, "kind": "process", "revision": record_revision},
               "Correction process receipt is owned by the source record.", refs("/citation_correction"))
        wrong = [oid for a in correction["mismatch_pdf_evidence"] for oid in objects.get(a["sha256"], [])]
        corrected = [oid for a in correction["corrected_pdf_artifacts"] for oid in objects.get(a["sha256"], [])]
        append("historical_correspondence", {"target_process": pid, "status": "mismatch", "basis": correction["disposition"],
               "source_object_ids": wrong, "target_object_ids": corrected, "canonical_receipt": refs("/citation_correction")},
               "Explicit wrong-work and corrected artifact hashes bind two disjoint target sets. Full original URL/work/authority/time stay at canonical receipt; not rejection or supersession.", refs("/citation_correction"))

    accounting = []
    # All leaves, including untouched narrative, remain addressable. Referencing
    # a receipt is NOT counted as representing its unresolved structured meaning.
    for pointer in leaves(source):
        matches = [a for a in assertions if any(r["file"] == file and r["exists"] and
                   (pointer == r["pointer"] or pointer.startswith(r["pointer"] + "/")) for r in a["receipts"])]
        top = pointer.split("/")[1]
        if top == "status":
            category = "compatibility_history"
        elif top == "redistribution":
            category = A
        elif top in {"published", "notes"} or pointer.startswith(("/provenance/license", "/provenance/local_archive", "/provenance/source_version")):
            category = A if any(a["class"] == A and "publication" in a["path"] for a in matches) else U
        elif (pointer in {"/id", "/type"} or
              (top == "artifact_manifest" and pointer.rsplit("/", 1)[-1] in {"sha256", "role", "final_url"}) or
              (pointer.startswith("/reviewed_object/repository_file_fingerprints/") and pointer.rsplit("/", 1)[-1] in {"sha256", "file", "commit"}) or
              pointer == "/reviewed_object/version" and primary in objects or
              pointer == "/reviewed_object/historical_dr_exact_artifact_match"):
            category = "proposed_structure"
        else:
            category = "canonical_receipt_reference"
        accounting.append({"receipt": receipt(file, source, pointer), "category": category})
    return {"id": sid, "file": file, "mapping_class": max((a["class"] for a in assertions), key=CLASSES.index),
            "candidate_using_proposals": candidate, "assertions": assertions,
            "structural_errors": validate(candidate), "round_trip": accounting,
            "round_trip_leaf_count": len(accounting)}


def build_report(root=ROOT):
    sources = sorted(p for p in (root / "research/sources").glob("*.md")
                     if p.name.upper() != "README.MD" and "TEMPLATE" not in p.name.upper())
    evpaths = sorted((root / "research/evidence").glob("EVD-*.md"))
    fixed = [CW, "decisions/DEC-0007-separate-source-state-dimensions.md", REVIEW + "adjudication-v1.md",
             REVIEW + "second-dry-run-spec-v1.md", "research/audits/DEC-0007-source-state-dry-run.json",
             "research/audits/DEC-0007-source-state-dry-run.md", "tools/research_integrity.py",
             "tools/source_state_scoped_dry_run.py", "tests/test_source_state_scoped_dry_run.py"]
    hashes = {p.relative_to(root).as_posix(): file_digest(p) for p in sources + evpaths + [root / f for f in fixed]}
    cw = json.loads((root / CW).read_text(encoding="utf-8"))
    first = json.loads((root / fixed[4]).read_text(encoding="utf-8"))
    by_source = {}
    for p in evpaths:
        e = extract_yaml(p)
        by_source.setdefault(e["source_id"], []).append((p.relative_to(root).as_posix(), e))
    cross_index = {r["source_id"]: i for i, r in enumerate(cw["records"])}
    rows = [map_source(p.relative_to(root).as_posix(), extract_yaml(p),
                       by_source.get(extract_yaml(p)["id"], []), hashes, cw,
                       cross_index.get(extract_yaml(p)["id"])) for p in sources]
    fixtures = runpy.run_path(str(root / "tests/test_source_state_scoped_dry_run.py"))["fixture_results"]()
    all_targets = [t["id"] for row in rows for t in row["candidate_using_proposals"]["targets"]]
    counts = Counter(r["mapping_class"] for r in rows)
    assertion_counts = Counter(a["class"] for r in rows for a in r["assertions"])
    return {"schema": "dec-0007-scoped-read-only-audit-v2", "baseline_commit": BASE,
            "policy_status": "proposed; no adjudication or migration authority",
            "scope": "Tracked text metadata only; zero API/model calls, browsing, private bytes or fresh availability/custody observations.",
            "input_sha256_lf_utf8": hashes,
            "receipt_contract": "JSON pointers address first fenced YAML / parsed JSON; exists distinguishes missing from null. value_sha256 hashes sorted compact UTF-8 JSON. File hashes bind the complete LF-normalized text, including narrative. No raw source bytes read.",
            "source_count": len(rows), "mapping_class_totals": {c: counts[c] for c in CLASSES},
            "assertion_class_totals": {c: assertion_counts[c] for c in CLASSES},
            "source_rollup_rule": "Maximum required action across candidate assertions: requires_new_adjudication > unresolved_or_unassessed > mechanical. This is counting, not a source quality/pass verdict.",
            "first_audit": {"source_count": first["source_count"], "same_source_ids": sorted(r["id"] for r in first["records"]) == sorted(r["id"] for r in rows),
                            "use": "Frozen historical comparison only. None of its flat proposed state values feeds this mapping."},
            "structural_checks": {"global_unique_target_ids": len(all_targets) == len(set(all_targets)),
                                  "record_errors": {r["id"]: r["structural_errors"] for r in rows if r["structural_errors"]},
                                  "scope": "S1-S4 proposed serialization conventions; does not certify the unextended candidate YAML."},
            "round_trip_category_totals": dict(sorted(Counter(x["category"] for r in rows for x in r["round_trip"]).items())),
            "normative_distinctions_not_safely_representable_in_unextended_candidate": PROPOSALS,
            "serialization_only_changes_proposed": [p["id"] for p in PROPOSALS],
            "remaining_live_scope_limits": "Rights scope/behavior normalization and manifestation selection are reported per assertion, not hidden in a raw-text substitute. Unspecified event times, historical bytes, upstream stability and fresh observations remain unknown. These are metadata limits, not policy failures.",
            "fixtures": fixtures, "records": rows,
            "no_canonical_migration": True, "no_policy_adjudication": True}


def render_markdown(report):
    lines = ["# DEC-0007 scoped-state dry run v2", "", "Read-only simulation; DEC-0007 remains proposed. No policy verdict or migration authorization.", "",
             f"Baseline: `{BASE}`. Sources: {report['source_count']}. Mapping totals: `{json.dumps(report['mapping_class_totals'])}`.", "",
             report["source_rollup_rule"], "", "Assertion totals: `" + json.dumps(report["assertion_class_totals"]) + "`.", "",
             "## Representation failures and serialization-only proposals", "",
             "The literal illustrated YAML does not define the following bindings. These are explicitly reported failures of the unextended serialization contract, not a claim that DEC-0007's invariants are impossible. The simulator tests S1-S4 only as proposals; the orchestrator must adjudicate them.", ""]
    for p in PROPOSALS:
        lines += [f"- {p['id']}: {p['distinction']} Proposed serialization only: {p['proposal']}"]
    lines += ["", "## Corpus and provenance limits", "",
              report["remaining_live_scope_limits"], "",
              "All inventoried artifact occurrences and selected repository files are distinct targets; matching a review fingerprint does not make that object reviewed. EVD events stay references to their sole canonical owner, never votes for source quality. Zero EVDs cannot vacuously create a reviewed source. All live observations remain unassessed; recorded custody is not a fresh physical check. No URL, SHA, source status, DOI or repository category is promoted into another axis.", "",
              "The JSON contains every candidate assertion's class/rule/exact receipt, every source YAML leaf's accounting, exact file fingerprints, and the fixture inputs/expected outcomes. Existing receipts preserve native prose, correction URLs/wrong-work identity, terms and historical extraction metadata; this is not counted as structured scope normalization. Complete file fingerprints also preserve non-YAML narrative. EVD/crosswalk receipts are not copied into new canonical records.", "",
              "Round-trip categories: `" + json.dumps(report["round_trip_category_totals"]) + "`.", "",
              "Structural results with proposed conventions: `" + json.dumps(report["structural_checks"]) + "`.", "",
              "## Bounded synthetic/adversarial fixtures", "", "These are synthetic, not additional real sources. PASS means the expected structural/negative behavior occurred under the reported serialization proposals, not policy acceptance.", "",
              "| Fixture | Expected behavior | Result |", "| --- | --- | --- |"]
    lines += [f"| {f['id']} | {f['expected']} | {'PASS' if f['passed'] else 'FAIL'} |" for f in report["fixtures"]]
    lines += ["", "## Per-source index", "", "Exact assertion paths and receipts are in the JSON record with the same ID. Unknown slots are audit accounting, not canonical assertions of falsehood.", "",
              "| Source | Mapping class | Targets | EVD review receipts | Open scopes |", "| --- | --- | --- | --- | --- |"]
    for r in report["records"]:
        c = r["candidate_using_proposals"]
        open_scopes = "; ".join(a["path"].removeprefix("/unresolved/") + ": " + a["class"] for a in r["assertions"] if a["class"] != M)
        lines.append(f"| {r['id']} | {r['mapping_class']} | {len(c['targets'])} | {len(c['review_provenance']['reviews'])} | {open_scopes} |")
    lines += ["", "Reproduce without writes: `py -B tools/source_state_scoped_dry_run.py --check`. No first-audit overwrite; no source/template/EVD/claim/decision/integrity mutation.", ""]
    return "\n".join(lines)


def outputs(root=ROOT):
    report = build_report(root)
    return {REPORT + ".json": json.dumps(report, ensure_ascii=False, indent=2) + "\n",
            REPORT + ".md": render_markdown(report)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--format", choices=("json", "markdown", "bundle"), default="json")
    args = parser.parse_args(argv)
    result = outputs()
    if args.check:
        bad = [p for p, text in result.items() if not (ROOT / p).is_file() or (ROOT / p).read_text(encoding="utf-8") != text]
        print("Stale/missing scoped reports: " + ", ".join(bad) if bad else "Scoped reports synchronized; no writes.")
        return int(bool(bad))
    print(json.dumps(result, ensure_ascii=True) if args.format == "bundle" else
          result[REPORT + (".md" if args.format == "markdown" else ".json")], end="")
    return 0


if __name__ == "__main__":
    # The fixture module imports tools.*; support direct invocation from any cwd.
    sys.path.insert(0, str(ROOT))
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
