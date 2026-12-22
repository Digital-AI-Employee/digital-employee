# Specification - Section 3: The Digital Employee

> **AUTHORITATIVE DEFINITION (change only by change request):**
>
> **A Digital Employee is an AI-powered software agent or a constellation of
> agents designed and legally deployed to execute tasks and functions
> traditionally performed by human employees. It integrates into the enterprise
> not merely as a tool, but as a digital worker capable of reasoning, deciding,
> and acting with a defined scope of autonomy.**

## 3.0 A relational view of the concept

The Digital Employee is not just an Agent; it is a formal Job Position
integrated into the organizational structure with clear reporting lines and
accountability. It is defined by its role, its responsibilities, and its
relationships to other entities in the enterprise.

![Figure 3.0 - A relational view between the concepts](../../assets/figures/figure-3-0-relational-view-of-concepts.png)

## 3.1 Distinction from traditional automation tools

Unlike traditional automation tools (RPA, scripts, macros) programmed to
perform specific, repetitive tasks, Digital Employees are intelligent agents
that learn, adapt, and make decisions. They handle more complex and dynamic
tasks and work alongside human employees as collaborators.

## 3.2 The six hallmarks and the DNA test

An AI system qualifies as a Digital Employee only if all six hallmarks hold:

1. **Performs Real Work** - not a passive assistant; it executes consequential,
   end-to-end workflows (e.g., resolves disputes, reconciles records, initiates
   procurement).
2. **Takes Instructions and Direction** - it does not define its own goals; it
   receives its mission, scope, and targets from a manager (typically human or
   hybrid).
3. **Autonomy within Guardrails** - bounded autonomy: it can execute
   independently but within policies, permissions, and escalation triggers.
4. **Accountable to Someone** - it answers to a named human owner who is
   accountable for its behavior, output, and compliance.
5. **Represents the Enterprise** - its actions reflect the enterprise's brand,
   tone, and policies; it represents, not merely operates.
6. **Accesses Enterprise Systems** - it operates across enterprise systems
   through governed identities, permissions, and APIs.

An AI system failing one or more of these traits does not qualify as a Digital
Employee. Applied as a DNA test:

| Candidate | Real work | Direction | Guardrails | Accountable | Represents | System access | Verdict |
|---|---|---|---|---|---|---|---|
| RPA bot | yes | yes | no | no | no | partial | Not a Digital Employee (tool) |
| Copilot assistant | no | yes | no | no | no | partial | Assistant, not an employee |
| Chatbot (generic) | partial | yes | no | no | partial | no | Lacks accountability and integration |
| Workflow automation | yes | yes | no | no | no | yes | Automation, not an employee |
| Digital Employee (true) | yes | yes | yes | yes | yes | yes | Qualifies under the definition |

## 3.3 The mental framing

Roles, tasks, skills, tools, KPIs, and processes frame the Digital Employee the
same way they frame a human employee.

![Figure 3.1 - The Digital Employee mental framing](../../assets/figures/figure-3-1-digital-employee-mental-framing.png)

## 3.4 The role taxonomy

The taxonomy ladder: Industry -> Segment -> Function -> Role Group -> Role ->
Job Title -> Job Description (Job Position instance). Appendix A carries the
seed role catalog; instances live in `catalog/entities/v1-alpha/`.

## 3.5 The three-layer AI workforce strategy

- **Layer 1 - Foundation (Today):** generic agents (copilots, chatbots),
  isolated wins, human-led workflows, limited governance.
- **Layer 2 - Departmental (Emerging):** digital employees embedded in
  workflows, task-level KPIs, platform oversight begins, arm's-length control
  models.
- **Layer 3 - Strategic (Future):** agentic digital workforce, hybrid
  requisitions, business outcome KPIs, DEP as control tower, board-level
  metrics (OQ, HPI).

![Figure 3.2 - A 3-Layer Approach to AI Workforce Strategy](../../assets/figures/figure-3-2-three-layer-ai-workforce-strategy.png)
