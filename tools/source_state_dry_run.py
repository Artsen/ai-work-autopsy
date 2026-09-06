"""DEC-0007 audit only: read tracked metadata, emit proposals, never migrate files.

No filesystem writes, network clients, private-corpus access, or inference calls.
Rules are conservative audit interpretations, NOT accepted migration policy.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys

try:
    from .research_integrity import extract_yaml
except ImportError:
    from research_integrity import extract_yaml

ROOT = Path(__file__).resolve().parents[1]
BASE = "ef51b48c384c51a801c244e7d66feef4a3c544ac"
REPORT = "research/audits/DEC-0007-source-state-dry-run"
CW = "research/DR-0002-source-crosswalk.json"
ENUMS = {
    "review_status": "discovered screened extracted reviewed rejected".split(),
    "version_status": "pinned mutable superseded unknown".split(),
    "artifact_status": "locally_retained externally_available unavailable unknown".split(),
    "publication_status": "peer_reviewed working_paper preprint standard documentation repository vendor framework other".split(),
    "rights_status": "redistribution_confirmed limited_excerpt_only metadata_only unclear".split(),
}


def pointer(data, path):
    """Resolve a JSON pointer into parsed YAML/JSON; missing is explicitly recorded."""
    for key in path.strip("/").split("/"):
        if isinstance(data, dict) and key in data:
            data = data[key]
        elif isinstance(data, list) and key.isdigit() and int(key) < len(data):
            data = data[int(key)]
        else:
            return {"field_absent": True}
    return data


def cite(file, data, *paths):
    return [{"file": file, "pointer": p, "value": pointer(data, p)} for p in paths]


def proposal(value, rule, evidence):
    return {"proposed": value, "basis": rule, "evidence": evidence}


def map_source(file, s, evidence, cw_index=None, cw=None):
    """Pure function. All returned assertions carry exact repository receipts."""
    def refs(*paths):
        return cite(file, s, *paths)

    p = s.get("provenance", {})
    obj = s.get("reviewed_object", {})
    row = cw["records"][cw_index] if cw_index is not None else None
    cwrefs = cite(CW, cw, f"/records/{cw_index}/conceptual_identity/source_type") if row else []
    kind = row["conceptual_identity"]["source_type"] if row else None
    evrefs = []
    for ep, e in evidence:
        evrefs += cite(ep, e, "/id", "/source_id", "/status", "/source_fingerprint", "/extraction", "/reviews")
    review_refs = refs("/status", "/review_provenance", "/intake/content", "/intake/evidence") + evrefs
    fps = obj.get("reviewed_representation_sha256", [])
    def passed(e):
        fp = e.get("source_fingerprint")
        reviews = e.get("reviews", [])
        return (e.get("status") == "reviewed" and fp in fps
                and e.get("extraction", {}).get("source_fingerprint") == fp
                and bool(reviews) and all(
                    r.get("result") == "pass" and r.get("run_id") == "REV-0010"
                    and r.get("source_fingerprint") == fp
                    and r.get("criteria") == "source-bounded evidence adjudication against extracted DR-0002 primary-source corpus"
                    for r in reviews))
    if evidence and all(passed(e) for _, e in evidence):
        review = proposal("reviewed", "Bounded to all currently registered source-derived EVDs: each has a fingerprint-matched REV-0010 pass. Not independent review, full-source review, or claim support. Roll-up scope must be ratified before migration.", review_refs)
    elif evidence and all(e.get("status") == "extracted" and not e.get("reviews") for _, e in evidence):
        review = proposal("extracted", "Current EVDs explicitly extracted, without recorded adjudication. Legacy source reviewed does not establish source-to-EVD review.", review_refs)
    elif row and not evidence and s.get("intake", {}).get("evidence") == "candidate only; no adjudication":
        review = proposal("extracted", "Structured primary-material notes are present; intake explicitly says no adjudication. Zero EVDs must not vacuously satisfy reviewed.", review_refs + refs("/summary", "/intake/extraction_completeness") + cite(CW, cw, f"/records/{cw_index}/zero_candidate_reason"))
    else:
        review = proposal("UNRESOLVED", "Legacy status and summary/EVD presence cannot establish the current review requirement. Missing review receipts do not prove that no historical review occurred. Screened versus structured-note extraction also needs a boundary.", review_refs + refs("/method/important_limitations"))

    v = str(p.get("source_version", ""))
    vrefs = refs("/provenance/source_version", "/provenance/local_archive", "/provenance/canonical_url", "/reviewed_object/version", "/reviewed_object/immutable_repository_commit", "/reviewed_object/specification_commit")
    commits = [obj.get("immutable_repository_commit"), obj.get("specification_commit")]
    if any(re.fullmatch(r"[a-f0-9]{40}", str(c or "")) for c in commits):
        version = proposal("pinned", "Explicit immutable repository/specification commit; a mutable landing page does not unpin the selected commit.", vrefs)
    elif re.fullmatch(r"\d{4}\.\d{4,5}v\d+", v) or re.search(r"\b\d{4}\.\d{4,5}v\d+\.pdf\b", str(p.get("local_archive", ""))):
        version = proposal("pinned", "Explicit version-qualified arXiv document identifier, not merely work-level DOI/URL. Does not assert retained bytes or historical correspondence.", vrefs)
    elif row and row["conceptual_identity"]["identifiers"].get("acl") == v:
        version = proposal("pinned", "Reviewed version explicitly selects the ACL document identifier in the crosswalk; not inferred from a DOI alone.", vrefs + cite(CW, cw, f"/records/{cw_index}/conceptual_identity/identifiers"))
    elif v.startswith(("W3C Recommendation ", "W3C Member Submission ", "RO-Crate Metadata Specification 1.2.0 (Zenodo ", "OPMW-PROV ontology release ", "SLSA specification v1.1 ")):
        version = proposal("pinned", "Explicit dated specification/release identity. Retired upstream SLSA is not project supersession: the record explicitly retains v1.1.", vrefs + refs("/notes"))
    elif "no immutable release identified" in v or "latest documentation snapshot; exact release not identified" in v:
        version = proposal("mutable", "Exact snapshot is fingerprinted but metadata explicitly says no immutable release identified. A snapshot SHA is not an upstream release.", vrefs + refs("/provenance/sha256"))
    else:
        version = proposal("UNRESOLVED", "No rule establishes one immutable reviewed-version target. A dated revision, displayed software version, DOI, or combined landing-page/specification bundle needs target/immutability adjudication.", vrefs)

    arefs = refs("/provenance/artifact_status", "/provenance/local_archive", "/provenance/sha256", "/reviewed_object/reviewed_representation_sha256", "/intake/artifact")
    if (p.get("artifact_status") == "archived" and "retained locally" in p.get("local_archive", "")
            and re.fullmatch(r"[a-f0-9]{64}", str(p.get("sha256", ""))) and fps
            and s.get("intake", {}).get("artifact") == "all inventoried hash/size checks passed"):
        artifact = proposal("locally_retained", "Tracked assertion of controlled local retention plus fingerprinted reviewed representations and recorded intake checks. Not a fresh filesystem existence/hash verification; private metadata is needed for that stronger claim.", arefs)
    else:
        artifact = proposal("UNRESOLVED", "Exact reviewed representation and its current availability are not established. URL/public manuscript/ChatGPT attachment is not proof of controlled fingerprinted retention or exact external availability. No network/private-corpus checks performed.", arefs)

    pubrefs = refs("/type", "/provenance/license", "/provenance/source_version", "/notes", "/method/important_limitations") + cwrefs
    license_text = str(p.get("license", ""))
    notes = " ".join(s.get("notes", []))
    if "No local Project Source; final" in p.get("local_archive", ""):
        publication = proposal("UNRESOLVED", "Final publication and alternative author/preprint manuscript are different targets; no exact reviewed version selected.", pubrefs + refs("/provenance/local_archive"))
    elif kind == "repository":
        publication = proposal("repository", "Explicit acquisition source_type repository. Content can simultaneously be a framework/specification (notably Development GenAI conventions); preserve that metadata.", pubrefs)
    elif kind == "standard" and "documentation" in v:
        publication = proposal("documentation", "Explicit reviewed-version text identifies documentation; coarse acquisition standard grouping is not maturity evidence.", pubrefs)
    elif kind == "standard" and "overview" in v:
        publication = proposal("UNRESOLVED", "Acquired overview is explicitly not the full specification; standard acquisition bucket versus framework/overview/documentation has no precedence rule.", pubrefs)
    elif kind == "standard":
        publication = proposal("standard", "Explicit specification/standard acquisition class. Preserve Recommendation/Member Submission/working draft/retired and exact document metadata; this is not an endorsement claim.", pubrefs)
    elif kind == "paper":
        publication = proposal("UNRESOLVED", "Paper is not an enum value. arXiv/ACL hosting, DOI, copyright, or framework content do not explicitly establish peer-review/maturity at this version; no inferred publication class.", pubrefs)
    elif "Peer-reviewed" in notes:
        publication = proposal("peer_reviewed", "Source notes explicitly identify the peer-reviewed version.", pubrefs)
    elif "working paper" in license_text.lower():
        publication = proposal("working_paper", "Existing metadata explicitly labels this work a working paper.", pubrefs)
    elif "preprint" in license_text.lower():
        publication = proposal("preprint", "Existing metadata explicitly labels the retained version a preprint.", pubrefs)
    elif s.get("type") in {"vendor-report", "vendor-guide"}:
        publication = proposal("vendor", "Direct legacy type label only; does not independently verify publisher incentives or maturity.", pubrefs)
    elif s.get("type") == "framework":
        publication = proposal("framework", "Direct legacy framework type label. Publication maturity remains unspecified; this illustrates the mixed axes rather than resolving them.", pubrefs)
    else:
        publication = proposal("UNRESOLVED", "No explicit permitted publication/maturity label. Do not infer from publisher/DOI/year or hide the missing class as other.", pubrefs)

    rights = s.get("redistribution", {}).get("classification")
    if rights in ENUMS["rights_status"]:
        rights_result = proposal(rights, "Exact redistribution.classification copy; retain the ENTIRE redistribution block, license, conditions, scope and terms URLs. This is not new rights clearance.", refs("/redistribution"))
    else:
        rights_result = proposal("UNRESOLVED", "License prose is not an explicit project redistribution posture. Do not turn a CC label or caution into newly established permission/policy.", refs("/provenance/license", "/redistribution"))
    dimensions = dict(zip(ENUMS, [review, version, artifact, publication, rights_result]))
    return {
        "id": s["id"], "file": file, "legacy_status": s.get("status"), "title": s.get("title"),
        "dimensions": dimensions,
        "unresolved_dimensions": [d for d, x in dimensions.items() if x["proposed"] == "UNRESOLVED"],
        "evidence_ids": [e["id"] for _, e in evidence],
        "preserve_without_lifecycle_conversion": refs("/reviewed_object/historical_dr_exact_artifact_match", "/citation_correction", "/redistribution", "/notes"),
    }


def input_paths(root):
    sources = sorted(p for p in (root / "research/sources").glob("*.md") if p.name.upper() != "README.MD" and "TEMPLATE" not in p.name.upper())
    evidence = sorted((root / "research/evidence").glob("EVD-*.md"))
    fixed = [CW, "decisions/DEC-0007-separate-source-state-dimensions.md", "decisions/DEC-0006-review-provenance-is-data.md",
             "reviews/REV-0010-dr-0002-evidence-adjudication.md", "research/SOURCE_TEMPLATE.md",
             "tools/research_integrity.py", "tests/test_research_integrity.py", "tests/test_dr0002_intake.py"]
    return sources, evidence, sources + evidence + [root / p for p in fixed]


def build_report(root=ROOT):
    sources, evpaths, inputs = input_paths(root)
    cw = json.loads((root / CW).read_text(encoding="utf-8"))
    by_source = {}
    for path in evpaths:
        e = extract_yaml(path)
        by_source.setdefault(e["source_id"], []).append((path.relative_to(root).as_posix(), e))
    rows = []
    cross_index = {r["source_id"]: i for i, r in enumerate(cw["records"])}
    for path in sources:
        s = extract_yaml(path)
        rows.append(map_source(path.relative_to(root).as_posix(), s, by_source.get(s["id"], []), cross_index.get(s["id"]), cw))
    counts = {d: {v: sum(r["dimensions"][d]["proposed"] == v for r in rows) for v in vals + ["UNRESOLVED"]} for d, vals in ENUMS.items()}
    return {
        "schema": "dec-0007-read-only-audit-v1", "policy_status": "proposed; no migration authority",
        "baseline_commit": BASE, "main_merge": "104adac53892a111a1cae3919eb34f29c1231bed",
        "scope": "Tracked metadata only, at recorded input fingerprints. No private metadata, network availability check, physical rehash, or semantic review. UNRESOLVED is an audit sentinel, not a proposed enum addition; unknown/unclear are not automatic fallbacks.",
        "input_sha256_lf_utf8": {p.relative_to(root).as_posix(): hashlib.sha256(p.read_text(encoding="utf-8").encode("utf-8")).hexdigest() for p in inputs},
        "source_count": len(rows), "legacy_status_counts": dict(sorted(Counter(r["legacy_status"] for r in rows).items())),
        "counts": counts, "unresolved_counts": {d: c["UNRESOLVED"] for d, c in counts.items()},
        "fully_resolved_sources": sum(not r["unresolved_dimensions"] for r in rows),
        "ambiguous_records": [{"id": r["id"], "file": r["file"], "dimensions": r["unresolved_dimensions"]} for r in rows if r["unresolved_dimensions"]],
        "later_migration_files": [r["file"] for r in rows] + ["research/SOURCE_TEMPLATE.md", "tools/research_integrity.py", "tests/test_research_integrity.py", "tests/test_dr0002_intake.py", "research/README.md", "tools/README.md"],
        "conditional_later_files": {"research/DR-0002-source-crosswalk.json": "Only if accepted policy adds current source dimensions; keep historical intake fields and rights blocks intact.", "research/DR-0002-source-crosswalk.md": "Only if current source-state display is added; preserve historical counts.", "tests/test_source_state_dry_run.py": "Retain this baseline audit; change its live-corpus freshness gate to fixture/baseline mode when an authorized migration changes inputs.", "tools/source_state_dry_run.py": "Freeze the audit rules/report; a later migrator must be a separate, authorized operation.", ".github/workflows/research-integrity.yml": "Already discovers all unittest tests; no workflow change required unless migration introduces a separate check command."},
        "records": rows,
    }


DISCUSSION = """## Findings and schema pressure (not a policy redesign)

Partial mapping is possible; a lossless, fully automatic corpus migration is not yet justified. These are conservative dry-run rules, not accepted schema or new source adjudication.

1. **Review scope:** 46 DR-0002 sources have a nonempty set of current EVDs whose REV-0010 passes match the reviewed fingerprints. The proposed reviewed value is bounded to that exact current EVD set, not full-source verification, independent review, or claim use. REV-0010 records `blind_to_prior_reasoning: false`; intake also records `independent_review: false`. The source packets' empty reviews and candidate-only prose are historical, not evidence that REV-0010 never occurred. Do not infer a pass from a legacy reviewed/canonical label. The survey companion has zero EVDs and structured extracted notes; it is not vacuously reviewed. Anthropic's one-slide record is legacy reviewed but its EVD-0018 remains extracted. Before migration, ratify roll-up scope, mixed/stale/disputed EVD handling, zero-EVD handling, and the treatment of legacy review without receipts. Adding/removing an EVD can change the roll-up; a scalar alone does not preserve its target set.
2. **Publication type versus maturity:** the scalar is not sufficient by itself. Crosswalk paper entries include legacy type framework, and paper is absent from the candidate enum. AgentTrace's AAAI copyright and PaperTrail's DOI/ACM permissions text do not prove the reviewed arXiv version's maturity. ACL/proceedings identity alone is not a new peer-review assertion. Conversely Dell'Acqua's Jagged Frontier notes explicitly say peer-reviewed, two records explicitly say working paper, and seven explicitly say preprint. Framework and vendor labels can coexist with journal/proceedings maturity; a priority rule is missing. W3C Recommendation and Member Submission both map to standard only if their distinct exact metadata survives. OpenTelemetry GenAI is a pinned repository containing Development conventions. SLSA v1.1 is retired but deliberately retained: upstream retirement is not project supersession. Report this pressure for policy adjudication; do not introduce replacement enums here.
3. **Version target and bundles:** CiTO has an ontology version plus mutable current/landing pages; SWHID has v1.2 specification sections plus an unversioned landing page. A single scalar cannot safely choose a bundle-wide target. OpenLineage's page displays 1.53.0 but records only an acquired HTML fingerprint, not an immutable release mapping. Those three remain unresolved. MLflow latest, Nanopublication working_draft, Trusty URI overview and OpenTelemetry overview explicitly lack immutable releases and map to mutable, despite saved snapshot hashes. A work DOI, date, or filename without a version does not automatically map to pinned. Agarwal's radiology note says the current August revision supersedes older project versions; it does not make the current record superseded or prove immutable upstream resolution.
4. **Local retention:** all 47 DR-0002 source packets themselves assert locally retained acquired corpus, archived status, exact fingerprints, and successful historical inventory checks. Thus a *recorded-retention assertion* can be mapped from tracked sources alone, without private manifests. Current physical existence, hash verification and resolution to a machine path require private/local acquisition metadata and bytes; this dry run does not reverify them. The other 30 records do not establish fingerprinted controlled retention. ChatGPT Project Sources are not automatically a controlled local/private exact-byte archive. A URL is not a current availability test.
5. **External/unavailable cases:** Cui and Walczak explicitly distinguish a paywalled final article from public alternative manuscripts and say there is no local Project Source. They do not identify an exact reviewed alternative or establish its current availability. Neither externally_available nor unavailable can safely describe the whole record; both stay unresolved. No clean positive exact-external-only or unavailable example is established by current tracked metadata. Those enum branches need fixtures and later adjudication, not browsing to fill this audit's gaps.
6. **Rights:** the 47 DR-0002 classifications map exactly: 23 redistribution_confirmed, 6 limited_excerpt_only, 1 metadata_only, 17 unclear. This is lossless only while preserving license, scope, conditions, terms URLs and third-party exclusions. ECP has distinct code/documentation terms; PaperTrail retains unresolved permission scope. The scalar alone loses information. The other 30 have license prose but no explicit project posture, so remain unresolved even when CC BY appears. No legal clearance is inferred.
7. **Correspondence/corrections:** all 47 retain `reviewed_object.historical_dr_exact_artifact_match` as an unresolved process-specific assertion. AgentTrace and Agent-Sentry retain their incorrect discovery URLs, wrong-work artifact hashes/roles, corrected canonical URLs and corrected hashes in `citation_correction`; wrong-work evidence is never part of the valid reviewed fingerprint set. These are work-identity mismatches, not a source rejection or superseded reviewed version. No new global historical status is introduced. Ragas' original/canonical repository correspondence and survey/companion differences likewise remain provenance.
8. **Legacy status compatibility:** observed values are candidate, canonical and reviewed; no rejected record exists. Canonical's former authority/curation role has no explicit counterpart, deliberately so in DEC-0007; preserve the exact legacy value instead of translating it into reviewed. Candidate mixes screened discoveries with extracted and subsequently adjudicated sources. Reviewed includes a partial slide and records without review provenance. Existing metadata may preserve descriptions but cannot reconstruct absent review events. Rejected is representable in principle only with the exclusion reason; the current corpus does not exercise that branch. No value should erase an exclusion or invent one.

## Compatibility/migration plan — later authorization required

1. Adversarially review DEC-0007 together with this audit. Resolve the listed source-specific UNRESOLVED cells and publication precedence, review roll-up, exact-artifact target and retention freshness questions. No accept/reject recommendation is executed here.
2. Freeze the approved policy version and pre-migration snapshots. Keep legacy status and all existing provenance, licenses, correspondence, artifact manifests and review receipts during compatibility. Do not repurpose nested provenance.artifact_status without an explicit adapter: its enum currently differs from the proposed top-level dimension.
3. Authorize a separate deterministic migrator only after that gate. Generate a proposed patch; reject ambiguous/incomplete cells, preserve IDs/URLs/fingerprints, validate before/after and retain a reversible mapping. Do not make claim/EVD support changes as a side effect.
4. Coordinate templates and deterministic checks. In tools/research_integrity.py, ALLOWED_STATUS[source], REQUIRED_FIELDS[source] and Record.status consumers need a compatibility strategy. The canonical-only MISSING_SOURCE_HASH/MISSING_SOURCE_VERSION checks must not disappear accidentally. EVIDENCE_USES_REJECTED_SOURCE and ACCEPTED_DECISION_WEAK_SOURCE_STATE require explicit replacement predicates/severities, not merely renaming fields. Source/extraction/review fingerprint agreement and enum checks should remain structural, never semantic truth or assumed independence. DEC-0007 does not yet supply the exact new accepted-decision gate.
5. Update tests/test_research_integrity.py legacy fixtures and candidate-source acceptance-gate expectations under the approved policy. tests/test_dr0002_intake.py currently asserts candidate source state and freezes full source-packet hashes; preserve historical-baseline tests while adding approved migrated-state expectations. Do not weaken artifact/citation/license and EVD invariants. CI already runs unittest discovery and integrity/claim-index checks; no immediate workflow rewrite is necessary.
6. Update source-facing guidance and any current-state crosswalk display together; retain historical DR-0002 facts. No claim, EVD or historical decision text requires mutation for the mechanical source migration. Any eventual DEC-0007 acceptance is a separate orchestrator/human action, not a migration side effect.

Exact later source-file targets (all 77 paths), required code/template/test/docs targets and conditional targets are enumerated in the JSON report under later_migration_files and conditional_later_files. There is no separate source JSON schema in the inspected repository: the Markdown template and deterministic validator are the active conventions.
"""


def render_markdown(report):
    lines = ["# DEC-0007 read-only source-state migration dry run", "", "Date: 2026-09-06. Baseline: `" + BASE + "`. PR #19 remains draft; DEC-0007 remains proposed. No canonical records or enforcement changed.", "",
             "The [JSON report](DEC-0007-source-state-dry-run.json) contains each proposal's exact file, JSON pointer into parsed YAML/JSON, existing value (or explicit field-absent marker), input fingerprints, and unresolved reason. All source records were parsed; no outside facts or private acquisition data were used. Input hashes normalize checkout line endings to LF. Run `py -B tools/source_state_dry_run.py --check` to reproduce both generated reports without writing anything.", "",
             f"Sources: **{report['source_count']}**. Fully resolved under these audit rules: **{report['fully_resolved_sources']}**. Records with at least one UNRESOLVED cell: **{len(report['ambiguous_records'])}**. Even resolved proposals require policy ratification; they are not authorization to migrate.", "", "## Counts", "", "| Dimension | Proposed values (including zero counts) | UNRESOLVED |", "| --- | --- | --- |"]
    for d, counts in report["counts"].items():
        lines.append(f"| {d} | " + "; ".join(f"{v}: {n}" for v, n in counts.items() if v != "UNRESOLVED") + f" | {counts['UNRESOLVED']} |")
    lines += ["", "UNRESOLVED is an audit sentinel, not a new enum. Missing facts are not silently converted to unknown, unclear, other, or discovered. Zero counts mean no qualifying tracked assertion under these rules, not proof the category cannot exist.", "", DISCUSSION, "", "## Per-source mapping", "", "Exact supporting receipts and unresolved explanations for every cell are in the JSON record with the same source ID. This table is only its compact index.", "", "| Source | Legacy | Review | Version | Artifact | Publication | Rights |", "| --- | --- | --- | --- | --- | --- | --- |"]
    for r in report["records"]:
        lines.append("| " + " | ".join([r["id"], r["legacy_status"]] + [r["dimensions"][d]["proposed"] for d in ENUMS]) + " |")
    lines += ["", "## Records requiring adjudication", "", "Each entry names the unresolved dimensions; exact reasons/receipts are in its JSON mapping. The global review-roll-up and publication-axis questions above still apply to resolved cells.", ""]
    lines += [f"- {r['id']}: {', '.join(r['dimensions'])}." for r in report["ambiguous_records"]]
    return "\n".join(lines).rstrip() + "\n"


def outputs(root=ROOT):
    report = build_report(root)
    return {REPORT + ".json": json.dumps(report, ensure_ascii=False, indent=2) + "\n", REPORT + ".md": render_markdown(report)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare generated reports; never write")
    parser.add_argument("--format", choices=["json", "markdown", "bundle"], default="json")
    args = parser.parse_args(argv)
    result = outputs()
    if args.check:
        bad = [p for p, text in result.items() if not (ROOT / p).is_file() or (ROOT / p).read_text(encoding="utf-8") != text]
        print("Dry-run reports synchronized; no writes." if not bad else "Stale/missing reports: " + ", ".join(bad))
        return int(bool(bad))
    if args.format == "bundle":
        print(json.dumps(result, ensure_ascii=True))
    else:
        print(result[REPORT + (".md" if args.format == "markdown" else ".json")], end="")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
