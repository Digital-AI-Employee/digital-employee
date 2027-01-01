# CR-DE-004 - Adopt the organisation's readiness and conformance path

**Status:** closed by implementation, 2027-01-01
**Owner:** Emmanuel A. Otchere
**Author:** Emmanuel A. Otchere
**Target:** `README.md`, `NOTICE`, `.github/workflows/validate.yml`,
`docs/licence-classes.yaml`, `docs/release-policy.md`

## 1. Objective

Bring the canonical repository onto the same footing as the rest of the
organisation: a stated scope with inbound and outbound references, the
organisation's NOTICE form, and CI that calls the organisation's shared
reusable validation workflow rather than a private copy of it.

## 2. Why

The organisation completeness gate reads the live organisation and evaluates
every repository against seven criteria, the licence posture, and a content
census. Before this change the canonical repository failed three of those
checks for reasons that were about the organisation's own machinery rather
than about the concept:

1. its README stated what the repository contains but did not state its
   scope or its references in the form the gate reads;
2. its NOTICE carried the licence text but not the house form, so it was not
   recognisable as a NOTICE a consumer could compare against the upstream
   ones;
3. its CI ran its own validators and never called the organisation's shared
   reusable validation workflow, which meant the organisation's gate and this
   repository's CI were two implementations of the same idea.

## 3. What was built

| | |
|---|---|
| Scope | `README.md` gains Scope, Inbound references and Outbound references sections, naming the upstream artefacts this repository consumes and the siblings that build on it |
| NOTICE | Restated in the organisation's house form, keeping the artefact-class explanation |
| Shared CI | The `organisation` job calls `Digital-AI-Employee/.github/.github/workflows/reusable-validate.yml` |
| Manifest | `docs/licence-classes.yaml` lists the new change request |

## 4. The decisions

1. **The shared workflow is called, not copied.** A repository that ships its
   own copy of the organisation's rules is not conformant: the gate would
   then be checking one implementation while CI runs another. The canonical
   repository already had richer validation than the shared workflow provides,
   so its own jobs stay and the shared workflow is added alongside them.
2. **The scope statement names real references.** The upstream artefacts are
   named with the identities the organisation's registry records, so a reader
   can resolve each one rather than infer it.
3. **The NOTICE keeps the artefact-class statement.** The house form is
   satisfied by adding the two upstream sections, not by removing the
   explanation of why this repository carries two licences.
4. **The release policy is corrected with the gate.** `docs/release-policy.md`
   stated that the gate fails for fourteen of the sixteen repositories. That
   was true when it was written and is not true now, and a policy that
   misstates the organisation's own state is a broken record. The policy now
   states what the gate reports, and keeps the content census apart from the
   seven criteria: thirteen sibling repositories hold a governance shell and
   no published content, and the policy says so rather than letting a green
   verdict stand for a content census.
5. **CR-DE-003 is left as it was written.** A closed change request is a
   historical record of a decision and its verification at the time. It is
   not rewritten; a status note points to the change that moved the verdict.

## 5. Impact

Documentation and CI only. The definition, the specification, the model, the
catalogue and the decision records are unchanged.
