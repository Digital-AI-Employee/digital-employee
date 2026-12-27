# Decisions - How Research Outcomes Reach the Specification

This is the index that connects the research programme to the rest of the
repository. It answers one question: a research artefact reaches the
specification only through a change request, never by being merged.

## The rule

1. **A research finding never edits the specification directly.** Artefacts
   under `research/` are non-normative. A conclusion recorded in a question, a
   hypothesis, an experiment or an evidence entry changes what the programme
   believes. It does not change what the repository asserts.
2. **A finding that would change normative content is raised as a Change
   Request.** It is raised as `CR-DE-<seq>-<slug>.md` under
   [`change-requests/`](../change-requests/README.md) and follows the process
   in that file: scope, motivation, artefacts touched, limits of the change,
   owner review and ruling, then implementation and closure with the commit
   SHA appended.
3. **The Definition may only change by a CR that names it in scope.** The
   authoritative Definition lives in
   [specification section 4.1](../docs/specification/specification-section-04-defining-digital-employee.md).
   A CR that does not name it in scope cannot alter it, and a research
   artefact that argues the Definition is wrong does not change it.
4. **The model, schemas, forms, catalog entities and the DNA test are
   normative too.** The same rule applies to them. `model/dna-test.yaml` is
   normative even though it looks like a table.
5. **The CR carries the reasoning.** The research artefact is cited from the
   CR as the source of the motivation. The CR is what the repository decides
   on; the research artefact is what it decided because of.

## From artefact to CR

| Research outcome | Route |
|---|---|
| A hypothesis is refuted and the refutation invalidates a normative rule | Raise a CR against the rule named in the hypothesis |
| A hypothesis is supported and would add or tighten a normative rule | Raise a CR that adds or tightens the rule, citing the evidence |
| An experiment produces a decision | Record the decision in the experiment file, then raise a CR if the decision implies a normative change |
| A question is answered in a way that only clarifies prose | Raise a CR against the prose, or close the question and record the clarification as a note |
| A question is answered in a way that changes the model, schema, form or catalog | Raise a CR naming the artefacts, with the intended machine-level change described |
| A finding is recorded but nothing normative follows | Leave it in `research/` and close the question |

## Sequencing

- A CR may cite an experiment that has not finished. In that case the CR states
  what is known at the time of filing and what remains outstanding, and it
  says so explicitly.
- An experiment may not be used to justify a CR that the experiment was
  designed to produce without stating that circularity. The experiment
  template requires the decision to be recorded separately from the findings,
  and the CR repeats the caveat.
- Where a finding conflicts with the source paper's own wording, the CR
  records the divergence in the manner already used by
  [CR-DE-001](../change-requests/CR-DE-001.md), which tracks a wording
  correction against the source.

## Current state

**No research finding has yet been promoted to a Change Request.**

The research programme was seeded alongside the 0.2.0 corrective release of
the specification. Its artefacts are proposals, its experiments are planned
and unrun, and its evidence register holds only the source paper and the
repository's own internally verified material.

The change requests that exist in the repository were both raised outside this
programme, and neither was raised by a research finding.

[CR-DE-001](../change-requests/CR-DE-001.md) tracked a wording correction
against the source and has been closed by
[ADR-DE-004](../docs/decisions/ADR-DE-004.md), which confirms the
repository's rendering of the Definition as authoritative.

[CR-DE-002](../change-requests/CR-DE-002.md) is open. It corrects the
OpenDEA relationship bindings and the metamodel pin, and its target list
includes `model/digital-employee.yaml`, `model/relationships.yaml`, the
metamodel pointer, the JSON Schema and the forms. The architecture decisions
behind it are recorded as
[ADR-DE-001](../docs/decisions/ADR-DE-001.md),
[ADR-DE-002](../docs/decisions/ADR-DE-002.md) and
[ADR-DE-003](../docs/decisions/ADR-DE-003.md).

Research artefacts that bear on the substance of CR-DE-002 are recorded in
[H-002](hypotheses/H-002.md), [H-003](hypotheses/H-003.md),
[H-006](hypotheses/H-006.md), [H-007](hypotheses/H-007.md) and
[H-008](hypotheses/H-008.md). Those artefacts do not change the change
request, and the change request does not settle them.

### Consequence for reading the repository

The specification, model, schemas, forms, catalog and DNA test are the
current, settled, and authoritative statement of the concept. The research
tree records what the programme suspects about that statement. Where the two
disagree, the specification governs until a change request says otherwise.
