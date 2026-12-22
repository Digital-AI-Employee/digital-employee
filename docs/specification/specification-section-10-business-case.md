# Specification - Section 10: The Business Case

## 10.1 Traditional FTE vs DECU-based accounting

The traditional model budgets workforce cost in FTE: salary, benefits,
overhead, and capacity in fixed annual units. The DECU-based model budgets work
capacity: a mix of human FTE and digital DECU matched to the task portfolio of
section 8.3.

- **FTE model:** static capacity, step-function scaling, cost dominated by
  compensation.
- **DECU model:** dynamic capacity, continuous scaling, cost dominated by
  platform, models, and operation.

## 10.2 Accounting paradigms

- **CapEx vs OpEx:** development and configuration of a digital employee can be
  treated as capitalizable development (an asset that is depreciated), while
  operation (model consumption, platform, supervision) is operating expense.
  The split follows applicable accounting rules for software development costs
  and the enterprise's policy; the business case form records the treatment per
  instance.
- **Asset view:** a well-governed digital employee accumulates value: domain
  adaptation, evaluation history, and integrations are durable improvements,
  analogous to the development of a human employee.

## 10.3 The realistic hybrid model

The defensible business case is hybrid: it does not assume wholesale
replacement. It (1) baselines the current task portfolio and its FTE cost,
(2) identifies automation potential and augmentation gains per task family,
(3) prices digital capacity in DECU, (4) nets out platform, supervision, and
governance costs, and (5) tracks realized value through the KPI dashboard and
the HPI/OQ movements of section 7.

The business case template (`templates/business-case-template.md`) and its
machine-readable form (`model/forms/business-case.form.yaml`) operationalize
this structure; the business case modeller (task MA-A-008) computes it.
