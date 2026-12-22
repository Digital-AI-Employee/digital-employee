# Specification - Section 8: Market and Procurement Management

## 8.1 From buying software to hiring workforce

Traditional software procurement focuses on features, uptime, and license cost.
Procuring a Digital Employee is closer to hiring: the buyer evaluates a role
candidate against a job description, required skills, and performance metrics,
then contracts for capacity and outcomes. The procurement flow below treats a
Digital Employee as a workforce acquisition, not a software acquisition.

![Figure 5.0 - The Procurement of Digital Employees](../../assets/figures/figure-5-0-procurement-of-digital-employees.png)

## 8.2 Refactoring work metrics and new performance models

### 8.2.1 Digital Employee Capacity Unit (DECU)

Beyond FTE: the limitations of traditional measurement. FTE assumes a static,
binary unit of human labor; digital labor is elastic, continuous, and
composable. The binary trap leads to systematic mismeasurement: organizations
count only fully automated tasks and miss the partial augmentation where most
value accrues.

The hidden capacity framework reframes digital employee investment: human
employees spend a substantial share of time on administrative and routine work;
releasing that share creates capacity without headcount growth. DECU quantifies
both sides of that equation.

### 8.2.2 The DECU framework

Definition and calculation: agent-hour equivalents and task throughput,
adjusted by automation potential and normalized against hourly rates, yield the
DECU value of a role or instance. The inputs, units, and guardrails are defined
as data in `model/metrics.yaml` (task MA-N-009) and computed by the DECU
calculator (task MA-A-002).

## 8.3 The hybrid requisition

Workforce planning in a hybrid enterprise starts from the work, not the worker.
A requisition decomposes a need into tasks, then assigns each task to a human,
a digital employee, or a shared pattern.

![Figure 5.1 - Hybrid Requisition](../../assets/figures/figure-5-1-hybrid-requisition.png)

## 8.4 Market implications

A market for digital labor emerges: role catalogs (Appendix A), capacity
pricing (DECU-based), and platforms (DEP, section 6) as the hiring and
management infrastructure. Procurement, HR, and EA disciplines converge on the
same entities: roles, skills, capabilities, processes, and metrics (OpenDEA
alignment, `model/digital-employee.yaml`).
