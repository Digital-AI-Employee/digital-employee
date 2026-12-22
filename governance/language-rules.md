# Language Rules - Digital Employee Concept Repository

These rules apply to every artefact in this repository (markdown, YAML, JSON,
code comments, commit messages).

## D-004: Character discipline

The following characters are forbidden in all artefacts:

- EN DASH (U+2013): use a hyphen-minus `-` instead.
- EM DASH (U+2014): use a hyphen-minus `-` or restructure the sentence.
- THREE DOT LEADER (U+2E3B).
- HORIZONTAL ELLIPSIS (U+2026): use three full stops `...` instead.

Rationale: diff stability, terminal rendering, and clean processing by
downstream machine pipelines.

## Standards-body embargo

References to certain proprietary or member-restricted standards bodies and
their document codes are embargoed in every artefact. Substitute open phrasing
instead, in this order of preference: ITU-T M.3050.x, ETSI TS, ISO/IEC, NIST.
Where the source paper cites an embargoed body, the distilled text names the
substitute and records the substitution; it never reproduces the embargoed
name or document code.

## Artefact titling

An artefact's title states its TYPE and its full level/scope span at every
level produced. Document title, H1 heading, and filename are derived from one
naming function: `<type>-<scope>-<name>`. Examples:

- `specification-section-03-digital-employee.md` carries H1 "Specification -
  Section 3: The Digital Employee".
- `figure-3-1-digital-employee-mental-framing.png` is Figure 3.1 of the
  specification.
