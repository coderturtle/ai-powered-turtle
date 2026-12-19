# Record keeper architecture strategy — Copilot context pack

## How to use
Copy Section 1 into enterprise Copilot, attach the current architecture/vendor assessments, data and security reviews, contingency asks, capability map and any business continuity/impact-tolerance information available. Run the prompts in Section 2 sequentially. Use approved internal sources; mark missing facts explicitly. This pack contains proposed framing, not an approved architecture or delivery commitment.

## 1. Context and strategic direction

### Executive context
We are evaluating alternatives to our existing record keeper for a regulated personal investing business. We need an executive walkthrough of strategic options while simultaneously reducing risk on the incumbent and preparing for a severe failure scenario within six months. The audience is senior business and technology executives. The deliverable is a concise 1–2 page architecture strategy and one slide, not a detailed solution design or vendor selection paper.

**Strategic thesis:** Reduce dependency today, protect business continuity, and transition towards a modular, data-led investment platform. Three concurrent delivery streams share one architectural direction but have different timescales, constraints and acceptance criteria.

### Three concurrent streams

| Stream | Purpose | Indicative outputs | Enduring value / convergence |
|---|---|---|---|
| Strategic replacement (medium term) | Evaluate alternative providers, determine capability sourcing and design an incremental migration path. | Capability and vendor assessment; sourcing decisions; target architecture; coexistence, migration and cutover approach. | New target platform based on explicit capability boundaries and data contracts. |
| Stabilise and decouple (immediate and ongoing) | Keep the existing business running while regaining control of selected capabilities and dependencies. | Reclaim customer experience where viable; obtain data; establish reconciliation and integration foundations; reduce coupling; secure operational runbooks and migration prerequisites. | Customer experience, reusable data/integration assets, lower migration risk and stronger operational control. |
| Emergency continuity (0–6 months planning scenario) | Prepare for the potential loss of the incumbent before strategic migration can complete. | Agreed minimum viable business scope; independently recoverable data; critical operation procedures; constrained manual/automated fallback capabilities; realistic rehearsals and activation criteria. | Retain and harden useful independent recovery capabilities; retire transitional work not justified in the target state. |

These streams run concurrently, not sequentially. Six months is the planning scenario, not a promise that a complete alternative platform can be delivered in that period. Confirm timelines, vendor facts, capacity and dependencies with owners.

### Architecture foundation 1 — Enterprise-owned data layer
Own the ability to access, understand, verify, retain and use our business data independently of a record keeper. Data extraction is a prerequisite, not the end outcome.

- Secure contractual data rights, complete historical and current data, schema/data dictionaries, provenance, usage rights, export cadence and operational documentation.
- Assess bulk extraction and incremental replication/CDC options, including AWS DMS if technically and contractually feasible. Do not prescribe it without confirming supported engines, connectivity and privileges.
- Establish fit-for-purpose governed storage, data contracts, lineage, reconciliation, freshness, completeness, access controls and auditability.
- Prioritise data needed for critical customer/account/position/cash/transaction records, in-flight activity, financial processing and migration; validate the actual domain model with SMEs.
- Distinguish the incumbent's authoritative transactional system, our independently accessible copy/read models, and any new authoritative transactional capabilities. A replica or analytical data platform is not an operational ledger.
- Enable CX read models, migration mapping, comparison and reconciliation, operational reporting and independently recoverable continuity data.
- Validate recovery, replay, temporal accuracy, cut-off points and ability to reconstruct positions against agreed evidence. Define how to handle stale, incomplete and inconsistent data.
- Separate a strategic data architecture from the independently recoverable data and tooling required under failure scenarios. Avoid common failure dependencies.

### Architecture foundation 2 — Capability-based modular architecture
Use business capabilities to determine boundaries, sourcing, sequencing, ownership and migration options rather than treating the record keeper as a single indivisible product.

- Map capabilities and dependencies (illustrative: CX, onboarding, customer/account management, holdings, transaction capture, ledger/record keeping, orders, cash, reconciliation, servicing, tax/reporting). Confirm actual scope and ownership.
- Decide deliberately which capabilities we own, buy, configure, retain or temporarily replace. Own critical boundaries, data contracts and orchestration decisions; owning a boundary does not require building the underlying capability.
- Decouple CX from vendor-specific internals via suitable domain interfaces, where feasible. Preserve end-to-end servicing and transactional controls, not merely the front end.
- Prefer stable versioned APIs/events, explicit ownership, fault isolation, standard integration patterns and controlled coexistence. Avoid indiscriminate microservices or unnecessary abstraction.
- Prefer capability-level migration seams, parallel processing/reconciliation where appropriate, controlled cutover and recovery. Avoid ungoverned dual writes; define authoritative system and transaction lifecycle at each migration stage.
- Evaluate vendor modularity in terms of actual independent adoption, deployment, licensing, data access, upgrade constraints and ability to substitute capabilities; do not assume advertised modules are independently replaceable.
- Favour secure engineering, automated tests, observable operations, vulnerability remediation, safe releases/rollbacks and rapid recovery.

### Strategic options for the executive walkthrough
Compare viable strategic shapes, not just vendor names. Use current internal evidence and avoid favouring one option without showing trade-offs. Suggested starting hypotheses:

1. **Vendor-led replacement:** adopt a relatively integrated replacement record keeper quickly, while retaining enterprise control of CX, data access and strategic boundaries.
2. **Progressive capability-led replacement:** extract/decouple capabilities and transition the core record keeper incrementally as seams allow, with controlled coexistence.
3. **Selective composition:** independently source or build selected strategic capabilities, retaining a specialist record keeping core. Avoid assuming we should build a ledger ourselves.

The emergency continuity stream is a preparedness response across these options, not a substitute for assessing the long-term architecture. Challenge whether the three options are distinct and feasible given the actual vendor landscape.

Compare speed to reduce dependency, time/cost and scarce skills, complexity/coexistence, operational and financial integrity, data control, future flexibility and exit, failure exposure, capability coverage and execution risk. Distinguish evidence from assumptions. No fabricated scoring, estimates, dates or vendor capabilities.

### Emergency continuity guardrails
Minimum viable business is a business and risk jointly agreed operating posture, not a minimum viable replacement record keeper. Determine which critical customer and financial outcomes must continue, which can run with controlled constraints, which can be deferred or suspended, and for how long. Consider visibility of accurate records, servicing, incoming/outgoing transactions, settlement, cash/holding reconciliation, regulatory reporting, exceptions and manual operations; these are candidate areas, not pre-approved scope.

Test distinct scenarios: short disruption, prolonged unavailability with last-known data, loss of processing/data feed, and permanent provider failure. Define triggers and activation authority, dependency availability, fallback limitations and RTO/RPO or other agreed tolerances. Stale data must be visible and protected from unsafe transactions. No new money movement or ledger changes without appropriate controls and authority. Rehearse end-to-end recovery, access, reconciliation, volumes, people, supplier dependencies and resumption. Have business, risk, data, security and operations specialists validate scope and feasibility.

Classify proposed emergency components before building them:
- **Reuse:** strategically aligned capability or foundation with appropriate controls.
- **Harden:** useful resilience asset retained only after verification, support and operational ownership are established.
- **Retire:** temporary workaround with explicit sunset and no unintended long-term dependence.

Do not let emergency standards silently become the production target or slow urgent decisions through excessive architectural design.

### Cross-stream architecture decisions and governance
- One shared capability map, data ownership/authority map, architecture principles, interface/data-contract decisions and dependency register; separate stream backlogs and acceptance criteria.
- Prioritise investments that unlock two or more streams, without creating shared live dependencies that undermine independent recovery.
- Review priorities at a lightweight cross-stream architecture forum; assign clear accountable owners and time-box exceptions.
- Define evidence gates: usable reconciled data under failure; business-agreed minimum scope and rehearsed recovery; independent vendor fit and feasible transition; proven coexistence/cutover; explicit retain/retire decisions.
- Track outcome measures: accessible/verified critical data, critical capabilities decoupled, demonstrable continuity within agreed tolerances, migration rehearsal/reconciliation progress and reduction of single-provider dependency. Establish baselines and targets; do not invent them.
- Requirements and design must be validated against applicable enterprise policy, financial controls, privacy, outsourcing and resilience obligations with the relevant specialists.

### Executive decisions to surface
- Agree the two strategic architecture foundations and concurrent streams.
- Endorse the minimum viable business definition process, contingency scenarios and priority access to data and operational knowledge.
- Agree the strategic options and evaluation criteria; identify investments safe to progress before vendor selection.
- Resolve shared capacity constraints, critical dependencies, operating ownership and decision rights.
- Agree next evidence checkpoints and conditions for deeper vendor due diligence, emergency readiness and migration investment.

Keep the narrative outcome-led: preserve business continuity, make future migration faster and reduce vendor dependency. Avoid presenting a conceptual architecture as an approved technical design or guaranteeing continuity without validation.

## 2. Copilot prompts

### Prompt A — Challenge and sharpen the architecture strategy
Act as a pragmatic Chief Architect supporting an executive decision on a strategic record keeper replatform. Use Section 1 and the attached internal materials. Reconcile conflicting assumptions explicitly and distinguish confirmed facts, proposals and open decisions.

Challenge whether the three concurrent streams actually converge. Focus on the two foundations: enterprise-owned data and capability-based modular architecture. Identify the top dependencies, especially data access, transaction authority and the ability to operate independently in the six-month failure scenario. Identify where acceleration in one stream might create duplication, unsafe dependencies or lock-in in another.

Return a concise table of at most eight material decisions or gaps: decision/gap, executive relevance, stream(s), dependency/evidence needed and proposed decision owner. Surface which investments can be made before vendor selection, which are contingent, and which emergency assets might later be retained, hardened or retired. Do not invent dates, capabilities, cost figures or confidence.

### Prompt B — Executive options appraisal
Using the context and internal materials, create a decision-oriented options appraisal comparing the strategic shapes in Section 1, revising them if internal evidence establishes a better set. Compare at most three credible options using a short table with criteria: speed to reduce dependency, delivery and operating complexity, skills/capacity, data control, financial/operational safety, modularity, exit flexibility and integration/migration risk. Use qualitative assessments with one short rationale where evidence supports them; mark unknowns. Distinguish the common preparedness stream from long-term sourcing choices.

Identify shared no-regrets actions, trade-offs, key assumptions and the decisions that can be taken now vs those needing further evidence. Do not turn this into a vendor selection, numeric business case, RFP or detailed solution design.

### Prompt C — Produce the executive 1–2 pager
Create an executive architecture strategy briefing of no more than two pages using the context and conclusions from Prompts A/B. Target approximately 500–750 words, using terse bullets, compact tables and one clear thesis.

Structure:
1. Decision and why now (one short paragraph).
2. Three concurrent streams (one table: intent, priority outputs, enduring contribution).
3. Two common architecture foundations (data control and modular capabilities; tangible outcomes rather than technology jargon).
4. Strategic options and trade-offs (compact comparison; contingency applies across options).
5. Convergence, key dependencies and decision gates (short bullets).
6. Executive asks and immediate next steps (at most five).

Make clear: the streams move at different paces; a minimum viable business is not a full replacement record keeper; independently accessible data is not an authoritative operational ledger; and no-regrets actions do not require a vendor commitment. Highlight business/risk validation of emergency scope and feasibility. Present assumptions explicitly, not as confirmed facts. Preserve the urgency while avoiding alarmist language. No generic architecture prose, detailed component design, unsupported promises or unnecessary repetition.

### Prompt D — Design the single executive slide
Create a single 16:9 executive strategy slide from the approved briefing. Do not create a dense technical architecture diagram.

Main headline: "Three delivery streams. One strategic architecture."
Make the diagram the dominant element: left-to-right time direction, three parallel horizontal lanes (Emergency continuity: 0–6 month planning scenario; Stabilise and decouple: immediate and ongoing; Strategic replacement: medium term). Show no unsupported milestones or guaranteed convergence dates. Label one or two key outputs per lane.

Show two shared horizontal architectural foundations spanning the lanes: enterprise-owned trusted data and modular capability boundaries. At the right, show the target outcomes: reduced vendor dependency, resilient business operations and a replaceable record keeping core. Show a distinct link from emergency continuity to an independently testable resilience capability, with temporary work explicitly retired where appropriate.

Use short labels, restrained colour, large readable typography and clearly labelled arrows. Add a single takeaway below: "Invest in data control and capability boundaries now; preserve strategic choices while protecting the business." If space permits, show a compact executive ask (agree direction, prioritise shared enabling work and validate emergency scope). Keep detailed options comparison in the briefing. No stock imagery, speculative architecture components or product names.

### Prompt E — Final executive challenge
Act as a sceptical CIO, COO and risk executive. Review the briefing and slide together. Identify the five hardest questions we should be prepared to answer (e.g. what can truly run if the provider fails, what data is required, what we need from the incumbent now, where scarce capacity goes, and whether re-use is realistic).

Check that the two foundations genuinely enable all three streams, the emergency fallback does not depend on a failed service, the alternatives are compared fairly, conditional reuse is clear, and risks are not concealed by a convergence arrow. Return only material edits and concise suggested answers grounded in internal evidence. Explicitly identify where we have no defensible answer yet.

