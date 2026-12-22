# Changelog

## 0.2.0 - 2026-12-22

Corrective release. The 0.1.0 distillation was not faithful to the source
paper; it reproduced a guessed structure, definition, hallmarks, metrics, and
role taxonomy. This release replaces it with a faithful distillation of
"Digital / AI Employee v1.0.0".

- Specification rewritten to the source's actual structure: sections 1-13 plus
  appendices A-D (was: invented sections 0-12 plus appendices A-E).
- Authoritative Definition replaced with the source wording (section 4.1).
- Six hallmarks replaced with the source's criteria (section 4.1.1); DNA test
  added as `model/dna-test.yaml` from Table 2.1.
- HPI corrected to Hybrid Productivity Index and OQ to Orchestration Quotient
  (were misnamed); DECU/HPI/OQ formulae and component ranges added as
  `model/metrics.yaml`.
- Digital Employee Platform features (Table 2.2) added.
- Catalog seed replaced: the six Appendix A role categories (was: five invented
  roles with invented skill and metric relationships).
- Forms and templates aligned to Appendices B, C, and D.
- Figure 2.1 renamed to its actual caption (maturity ladder).
- Machine assets started: `scripts/decu.py`, `scripts/validate.py`, CI workflow.

## 0.1.0 - 2026-12-22

Initial seed.
