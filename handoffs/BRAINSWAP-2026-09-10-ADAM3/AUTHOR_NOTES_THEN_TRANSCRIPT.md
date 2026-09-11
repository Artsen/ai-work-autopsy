# Author notes first; ADAM 3 transcript second

This ordering is intentional and should be preserved unless John explicitly changes it.

## Why notes come first

John has just completed a whole-book read/listen and has his own artifact-level reaction. That reaction is the highest-value next input for manuscript quality because it reflects the book as experienced, not the process that produced it.

Reading the ADAM 3 transcript first risks contaminating that interpretation. A successor agent could become fascinated by process details, reconstruct motives John did not experience as important, or start defending prose because the underlying work was rigorous.

Therefore the next agent should treat John's notes as **reader-state evidence about the manuscript**, not as another review to average with model outputs.

## Recommended sequence

### Phase 1 — establish the feedback target

When John provides his notes:

- preserve his wording;
- determine which exact artifact he read (`v2`, `v3`, or another exact file/commit);
- if the artifact identity is genuinely unresolved after reading the notes, ask one narrow question before editing;
- do not retroactively move feedback from one artifact to another.

### Phase 2 — adjudicate the author's notes before prose edits

Read the whole set of notes before making manuscript changes.

For each meaningful note, determine:

- what ordinary-language problem John is identifying;
- where it appears in the artifact;
- whether it is local or whole-book;
- whether it concerns story, pacing, voice, accessibility, factual accuracy, attribution, evidence density, humor/rhythm, practical payoff, or ending;
- whether the note conflicts with another note or with a hard research boundary;
- what change would actually repair the artifact rather than merely `address feedback`.

Create a durable author-feedback adjudication artifact before assembling the successor manuscript. Do not convert John's notes into fake empirical evidence.

### Phase 3 — only then inspect the full ADAM 3 export

John plans to upload the raw full ADAM 3 transcript in the next chat. Treat it as private source material analogous to the full ADAM 1 / ADAM 2 exports.

Do **not** commit the raw export to the public/research repository.

Use it for:

- direct human/ADAM quotes worth considering;
- exact chronology when Git + transcript together establish it;
- attribution (`who noticed / decomposed / executed / decided`);
- process scenes that V3.1 still omits;
- voice evidence: how John actually talks when reacting, redirecting, joking, misunderstanding, or rejecting work;
- handoff/continuity events specific to ADAM 3;
- manuscript-development scenes, especially John's live reader reactions and the decisions they caused.

Do not use it to:

- override John's manuscript-read notes;
- infer contribution from token count;
- turn every chat event into a scene;
- publish private content by default;
- retroactively pretend ADAM 3 events happened during the original weekend if they occurred during later manuscript reconstruction;
- collapse direct quotes, model summaries, and later reconstruction into one provenance class.

### Phase 4 — reconcile the two lanes

After author-note adjudication and transcript reconstruction exist separately, compare them.

Useful questions:

- Does the transcript provide a better scene for a problem John identified in his read?
- Does it reveal that a manuscript line attributes agency incorrectly?
- Does it contain direct language that sounds more like John than the current polished prose?
- Does it add a later manuscript-development scene that belongs in the book, or is it merely production history that belongs in the repo?
- Does implementing a transcript-derived scene improve the reader problem John actually reported?

The transcript should earn its way into the manuscript through those questions.

### Phase 5 — assemble a successor artifact

Only after the two lanes are reconciled should the next agent build a successor whole-book artifact.

Preserve the current v2/v3 files. Do not overwrite them.

Naming can be chosen after the scope is known. If the changes remain an editorial continuation of V3.1, a next reader-draft version is appropriate. If John's notes require a materially different structure, record why before escalating the version label.

Then run support/semantic-drift checks, but remember that these are not reader approval. The next author read comes before any fresh paid/heterogeneous reader panel.

## Priority rule when evidence conflicts

For lived experience / voice / whether the book works as a book: John's direct read reaction has priority.

For exact repository state: live Git has priority.

For exact chat wording/interaction chronology: raw transcript + Git anchors have priority over handoff summaries.

For external empirical claims: canonical source/evidence records have priority over manuscript rhetoric or chat summaries.

For current project policy: current canonical decisions/policies have priority over old chat instructions.

The purpose of the BRAINSWAP is to make those authorities easier to keep separate, not to give the next agent one giant summary to trust blindly.