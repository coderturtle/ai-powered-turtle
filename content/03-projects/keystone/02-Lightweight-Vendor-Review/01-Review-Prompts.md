# Lightweight vendor review — copy/paste prompts

## Context

We are screening alternative record keeping platforms for a regulated UK/European personal investing business. Two draft documents cover high-level architecture and data/security, with RAG and high-level vendor questions. Data/security were initially covered by architecture because specialists were unavailable.

This is a shortlist assessment, not an RFP, full due diligence or formal security approval. Preserve existing structure and brevity. Look for decision-changing gaps, evidence and differentiators. Consider two strategic architecture foundations: enterprise-owned data and capability-based modular architecture, plus ability to remediate vulnerabilities rapidly and safely.

Apply the accompanying RAG and assurance guidance. Initial screening priorities: P0 answer needed for shortlist; P1 before preferred vendor decision; P2 later due diligence. These are decision gates, not severity labels. Do not turn desirable capabilities into mandatory criteria without confirmation.

## Prompt 1 — Copilot: review existing architecture assessment

Act as a critical Head of Architecture reviewing this draft. Retain the current format and RAG ratings as a starting point. Identify material omissions across:
- Strategic fit, capability boundaries and architecture currency.
- Independent adoption, deployment, scaling and replacement of capabilities; actual data/runtime/licensing coupling versus advertised modules.
- Ownership of CX, orchestration, business rules and integration; configuration versus bespoke forks.
- API/event maturity, batch dependencies, compatibility, idempotency, replay and error handling.
- Performance, peak financial processing windows, resilience, observability and deployment model.
- DevSecOps and engineering maturity: automated regression and financial integrity testing, safe releases/rollbacks, independently deployable fixes, dependency visibility and remediation across supported versions and customer environments.
- Migration/coexistence, authoritative system at each stage, reconciliation, cutover and exit.
- Vendor roadmap, support/upgrade model and practical ownership boundaries.

Prioritise up to eight material amendments (fewer where sufficient). Return a concise table: existing section, proposed addition/rewording, P0/P1/P2, evidence required. Distinguish a missing question from a confirmed vendor deficiency. Do not rewrite wholesale or add generic prose. Do not assign RAG ratings without suitable evidence.

## Prompt 2 — Copilot: review existing data/security assessment

Act as a financial services data and security architecture reviewer of this preliminary document. Validate coverage of:

**Data:** contractual rights and independent access; completeness of historical/current customer/account/holdings/transactions/cash records; data model and dictionary; financial integrity, reconciliation, audit and lineage; batch/real-time delivery; bulk export and replication/CDC; quality, freshness and schema evolution; residency, retention, privacy and contractual exit; usable data during vendor failure; migration/parallel run evidence. Separate export/replica availability from ability to operate an authoritative ledger.

**Security & resilience:** access/SSO/MFA/privilege and segregated duties; encryption/key management; tenant isolation; security logs; independent assurance; vulnerability management and secure supply chain; independent penetration tests and remediation; incident notification; backups and demonstrated recovery of financial processing; RTO/RPO; dependency and subcontractor risks; applicable FCA/DORA/data protection obligations, audit/access and exit support.

**Rapid remediation:** time from discovery to mitigation and production fix; exposure inventory; ability to patch independently of major releases; supported-version/customer coverage; emergency testing and safe rollout/rollback; demonstrated anonymised examples.

Use the assurance shortlist to identify relevant reports and certifications, their scope and exceptions. Do not infer compliance or approve security. Return at most ten decision-changing amendments with existing section, concise question, priority and evidence. Identify any areas that specifically require data/security/resilience SME validation.

## Prompt 3 — Copilot: consolidate and quality-check

Review both drafts together. Preserve their current lightweight structure.

- Consolidate overlapping questions and remove generic or low-value ones.
- Challenge any RAG that is inconsistent or unsupported. Keep rating and evidence confidence distinct.
- Return the top 12–15 questions or material evidence requests across the two documents (not 15 per document).
- Flag potential disqualifiers, strategic differentiators, unresolved critical unknowns and questions deferred to due diligence.
- Identify any enterprise requirements that must be confirmed by risk/security/procurement before treating a certification or other criterion as mandatory.

Give a compact table: area, question/change, P0/P1/P2, evidence, current/proposed RAG if justified, evidence confidence. No wholesale rewrite. Do not silently change a rating or invent vendor facts.

## Prompt 4 — Opus: independent strategic challenge

Act as an independent, sceptical enterprise architect reviewing the approved assessment drafts and relevant evidence. Use the context pack and existing reports if permitted; otherwise use the sanitised source-referenced summary. Do not simply repeat the originating review.

Test these hypotheses:
1. Vendor modularity may be commercial packaging rather than independently replaceable capabilities.
2. The vendor may control our CX, data access, integration model or release schedule in ways that undermine future flexibility.
3. Data exports and DR assurances may not enable independent recovery, financial reconstruction or migration.
4. DevOps claims may not demonstrate rapid, safe remediation of critical vulnerabilities across deployed versions.
5. Certifications may exclude the actual platform, services or subcontractors in scope.

Try to refute each hypothesis using evidence; distinguish confirmed issue, plausible risk and unresolved unknown. Surface at most five potential decision blockers, five meaningful differentiators and five high-value follow-up asks (fewer where sufficient). Explain what evidence would change the conclusion. Challenge whether the assessment is comparable across vendors.

Do not conduct a full RFP, redesign the platform, invent evidence or assert regulatory compliance. Return concise, reviewable amendments and unresolved decisions only.

## Prompt 5 — Copilot: apply approved amendments

Use the original assessment documents and the accepted review decisions. Integrate changes into existing rows where possible, retaining the high-level RAG model. Reduce prose and duplicate questions. Explicitly label preliminary areas requiring specialist validation. Provide a short change list and leave all unsupported ratings as proposed or unknown. Do not imply sign-off.
