Build an inductive evidence map from the JSON corpus appended after this instruction.

Do not start from a predetermined number of categories. Create only groupings that improve understanding of the evidence. A record may belong to more than one cluster when that is substantively necessary; if so, explain the overlap rather than using multi-membership casually.

For every cluster, report the supplied opaque `blind_id` values and unique `source_family_id` values so evidence-record count is not mistaken for source independence. Make within-cluster heterogeneity and contradictory/tension evidence visible.

Return valid JSON only with this top-level shape:

{
  "summary": "short description of the structure that emerged",
  "clusters": [
    {
      "cluster_id": "C01",
      "label": "short neutral label",
      "description": "what practical problem, condition, or function unifies these records",
      "blind_ids": ["B001"],
      "source_family_ids": ["S001"],
      "boundary": "what belongs here and what does not",
      "heterogeneity": ["important differences that should not be flattened"],
      "tensions_or_counterevidence": ["conflicting, null, or limiting findings"],
      "practitioner_implication": "bounded implication, if warranted; otherwise say not established"
    }
  ],
  "cross_cutting_relations": [
    {
      "description": "relationship spanning multiple clusters",
      "cluster_ids": ["C01"],
      "blind_ids": ["B001"]
    }
  ],
  "orphans": [
    {
      "blind_id": "B001",
      "reason": "why forcing it into a cluster would distort the evidence"
    }
  ],
  "forced_fit_warnings": [
    {
      "description": "where a compact grouping would hide a material distinction",
      "blind_ids": ["B001"]
    }
  ],
  "missing_evidence_questions": ["question suggested by a gap or weakly supported bridge"],
  "compact_ontology_verdict": {
    "verdict": "warranted | not_warranted | ambiguous",
    "reason": "why the corpus does or does not justify a compact top-level model"
  },
  "notes_on_corpus_composition": ["imbalances, source concentration, or mixed evidence roles that affect interpretation"]
}

Do not use a scalar score to rank the ontology. Do not call a cluster strong merely because it has many evidence rows. Do not attempt to reverse-engineer the opaque identifiers. The useful output is the underlying grouping, its evidence boundary, and where it breaks.

---

CORPUS JSON FOLLOWS
