# Specification - Section 2: Key Concepts and Terminology

## 2.1 Concepts

**Large Language Models (LLMs).** Trained on massive text datasets, LLMs
understand context, generate human-like text, and perform a wide range of
language-related tasks: translation, summarization, question answering, content
creation.

**AI Agents.** Autonomous entities that perceive their environment through
sensors and act upon it through actuators to achieve specific goals. Key
characteristics: autonomy (operate without direct human intervention),
reactivity (perceive and respond to changes), pro-activeness (take initiative,
exhibit goal-directed behavior), social ability (interact with other agents and
with humans).

**Agentic AI.** Systems designed to act with a high degree of autonomy,
performing tasks and making decisions on behalf of a user or another system.
Key characteristics: goal-driven autonomy (break down complex goals into
sub-tasks and execute them), tool use (APIs, web browsing, code execution),
memory and context (retain information from past interactions to inform future
actions).

**Multi-Agent Systems (MAS).** Multiple interacting intelligent agents used to
solve problems difficult or impossible for a single agent, with collaboration
and coordination toward a common goal.

**Crews and Flows.** Frameworks to orchestrate multi-agent systems: a Crew is
a collaborative group of AI agents with specific roles working together; a Flow
is an event-driven orchestration that manages and automates complex workflows
across agents.

**Agent-to-Agent (A2A) protocol.** An open protocol enabling communication and
interoperability between opaque agentic applications, allowing agents from
different vendors and platforms to collaborate.

**Model Context Protocol (MCP).** An open protocol that standardizes how
applications provide context to LLMs, enabling AI models to connect to diverse
data sources and tools.

**The Digital Employee.** An AI-powered software agent, or a constellation of
agents, that performs the tasks and functions of a human employee. See
section 3 for the authoritative Definition.

**Fleeting vs Embedded.** Fleeting: generic task productivity tools such as
copilots, with low integration and low process specificity. Embedded: the
Digital Employee, with deep enterprise context, an operating model around
roles, tasks, skills, tools, and processes, and high process specificity.

![Figure 2.1 - Fleeting vs Embedded](../../assets/figures/figure-2-1-fleeting-vs-embedded.png)

## 2.2 Aspects: Automation and Augmentation

Automation: AI performs tasks previously done by humans, increasing efficiency
and reducing costs. Augmentation: AI enhances human capabilities, enabling
better decisions and more effective work. The Digital Employee is primarily an
augmentation play, with automation of the routine as the mechanism that frees
human capacity.

## 2.3 Aspects: Agents and Agency

Agency is the capacity of an AI system to act independently and make choices.
The enterprise question is not whether agents have agency, but how much, where
it is bounded, and who answers for it. These bounds are set by the charter and
enforced by the platform (sections 6 and 9).

## 2.4 Forms and Properties

The concept is developed through forms (structured artefacts that capture an
instance) and properties (the attributes those forms record). The three
canonical forms:

- **Charter**: mission, responsibilities, required skills, performance metrics,
  reporting lines, autonomy boundaries (Appendix C).
- **Business Case**: need, solution, costs, benefits, risks, recommendation
  (Appendix B).
- **KPI Dashboard**: the performance, capacity, reliability, compliance, and
  quality measures of an instance (section 7.4).

Machine-readable definitions of these forms live in `model/forms/`; their
human-authored counterparts live in `templates/`.

## 2.5 Further aspects

Trust (built on reliability, transparency, and explainability), Ethics
(fairness, accountability, transparency), Supervision and Oversight (monitoring
and control aligned to the arm's-length principle), Liability (legal
responsibility for actions and decisions, section 9), Economics and Work
redesign (impact on jobs, skills, and wages, sections 8 and 10).
