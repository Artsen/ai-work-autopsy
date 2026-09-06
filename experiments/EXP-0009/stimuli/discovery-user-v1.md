Research this question from scratch using web search:

**What does empirical research show about when and why generative-AI-assisted knowledge work succeeds, fails, or produces mixed outcomes, and which design or management choices have evidence for changing those outcomes?**

Focus primarily on work published from 2022 through the present, while allowing an older directly relevant human-AI study when it materially clarifies a mechanism or comparison. Search broadly across disciplines rather than assuming one occupational domain or one preferred intervention.

Find **15–30 high-priority candidate works**. Do not maximize citation count. Favor works that could materially change how someone understands or organizes serious AI-assisted knowledge work.

For each candidate, preserve a primary-source URL when possible and identify the specific result that makes the work relevant. Distinguish direct empirical results from author interpretation and from your own synthesis. Include limitations and setting boundaries. Seek contrary and null evidence rather than only successful deployments.

After candidate discovery, generate themes from the found literature. Do not use or infer a hidden project framework.

Return valid JSON only with this top-level shape:

{
  "research_question": "the question above",
  "candidate_works": [
    {
      "candidate_id": "S01",
      "title": "",
      "authors": "",
      "year": 0,
      "source_type": "experimental | observational | survey | systematic_review | review | preprint | vendor_report | technical | conceptual | other",
      "primary_url": "",
      "doi_or_arxiv": "",
      "population_or_domain": "",
      "task_or_setting": "",
      "model_or_tool": "",
      "specific_result": "what was actually observed or reported",
      "authors_interpretation": "if materially distinct from the observed result",
      "boundary_or_limitation": "",
      "why_material": "why this could change the organization, scope, or practical conclusions of a knowledge-work synthesis",
      "finding_direction": "positive | negative | null | heterogeneous | mixed | methodological | not_applicable",
      "verification_status": "candidate_for_primary_source_verification"
    }
  ],
  "emergent_themes": [
    {
      "theme_id": "T01",
      "label": "",
      "description": "",
      "candidate_ids": ["S01"],
      "tensions_or_boundary_conditions": [""]
    }
  ],
  "contradictions_or_tensions": [
    {
      "description": "",
      "candidate_ids": ["S01"]
    }
  ],
  "likely_evidence_gaps": ["questions for which the search found weak, indirect, or contradictory evidence"],
  "search_limitations": ["limitations of this one web-enabled research pass"],
  "compact_synthesis_verdict": {
    "verdict": "warranted | not_warranted | ambiguous",
    "reason": "whether the discovered literature supports a compact top-level organization"
  }
}

Do not label a candidate as verified simply because you found a citation. Do not report an effect as causal unless the underlying design warrants it.