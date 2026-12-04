# Experience specification
Design for a live executive conversation, not a dashboard. Calm editorial typography, restrained colour, high contrast, no novelty for novelty's sake. Progressive disclosure; visible distinction between fact, estimate, hypothetical result and decision. The model drives every display. Three modes: guided 15–20m walkthrough, workshop (editable scenario fork), evidence explorer (traceable details). No external runtime calls. No confidential artifacts in URLs or browser persistence unless approved. Export scenario and decision record with classification and explicit confirmation.

## Storyboard
1. The clock: supplier trigger, actual decision deadline, evidence and consequences of delay. Unknown deadline is prominent.
2. Five doors: compare exit/partner/acquire/replatform/stay, option-specific gates and economics. No default winner.
3. Build the minimum viable business: choose product families and service outcomes; show exclusions and obligations, 2027 vs 2031.
4. Economics laboratory: baseline/variant, revenue/cost bridge, absolute/incremental NPV, cost to serve/scale, sensitivities and assumptions. No fabricated precision.
5. Capability atlas: lenses for execution/accountability, differentiation, cost, risk; select product or process; highlight impacted dependencies with evidence.
6. Follow a customer: compare current/target swimlanes and migration variants; show failures, history and asset/tax risks, unknowns.
7. Architecture and organisation: map capabilities to teams, provider and data authority; current to target; show why boundary exists and trade-offs.
8. Protect the present: roadmap triage and option-dependent value; show cost of premature commitments.
9. Decision room: timeline, SMEs, hard gates, unresolved questions, named owner/date and decision export.

## Vertical slice
One synthetic ISA journey from strategy to capability to provider boundary to transfer risk to economic lever to decision. Alter a driver, see all relevant summaries update; switch scenario, preserve baseline; inspect provenance and export. Then expand. Interactions must convey causal relationships supported by model; do not simulate unsupported economics of arbitrary ownership changes (show uncosted change instead). Avoid drag-and-drop for its own sake. Keyboard access, reduced motion, meaningful labels, accessible charts/tables, readable print summary. Test 1280x720 and larger, mobile reading if useful. No 3D requirement. No live LLM in demo.

## Technical direction
Default proposed React + TypeScript + Vite using approved dependency versions; simple CSS/SVG and deterministic pure functions. React Flow optional for relationship graph only; Observable Framework alternative if reactive narrative dominates. Do not combine frameworks by default. Schema validation, stable IDs, scenario version/hash, static approved synthetic data, restricted evidence referenced rather than embedded. Keep UI, model, input adapters, export and tests separate. Corporate data must not be bundled unless authorised for every viewer; a static app cannot enforce field-level access. Choose secure hosting/SSO if needed; no deployment in starter.
