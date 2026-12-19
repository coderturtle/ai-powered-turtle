# Review guardrails and assurance shortlist

## RAG — keep capability fit distinct from confidence

| Rating | Meaning |
|---|---|
| Green | Evidence supports meeting the assessed requirement; if only vendor asserted, show that explicitly and do not imply assurance. |
| Amber | Partial fit, constraint or remediation required. |
| Red | Confirmed material shortfall or unacceptable risk. |
| Grey / unknown | Not answered, not assessed or inadequate information to judge. |

Evidence confidence: verified / vendor asserted / assumed / unknown. Materiality: critical / high / medium / low. Where the existing document does not allow grey, retain its format and make unknown explicit rather than silently converting unknowns to green or red. Separate business/technical impact, evidence confidence and decision gate (P0/P1/P2).

## High-value vendor questions

Use these as a challenge checklist, not automatic additions to the existing review.

| Area | Question | Example evidence |
|---|---|---|
| Modularity | Can critical capabilities be adopted, deployed, upgraded and replaced independently? | Capability/dependency map and live examples |
| CX control | Can we own customer journeys and business rules without relying on vendor UI or bespoke forks? | API and workflow boundaries |
| Data | Can we independently access complete, timely, reconstructable and reconciled financial records? | Sample export, dictionary, lineage, reconciliation |
| Integration | Are APIs/events first-class, reliable and versioned, or wrappers over tightly coupled batch processes? | Contracts and failure/replay examples |
| Financial integrity | How are processing correctness, audit, duplicate handling and exception management demonstrated? | Reconciliation controls and relevant reports |
| DevSecOps | How rapidly can the vendor identify affected deployments and safely deploy fixes? | Anonymised recent critical remediation timeline |
| Release safety | Can patches be distributed separately from major upgrades across supported versions? | Test/rollback evidence, patch distribution policy |
| Recovery | Can the actual service and financial processing recover within agreed tolerances? | Latest exercise results and limitations |
| Migration/exit | Can we coexist, migrate progressively, reconcile, cut over and retrieve data during exit? | Migration and exit examples, export timings |
| Assurance | Does independent assurance cover the legal entity, platform, hosting and relevant controls we are buying? | Current scoped reports/certificates and exceptions |

## Proposed assurance priorities

The priorities below are screening proposals, not established corporate or universally mandatory legal requirements. Confirm applicability and acceptability of equivalent evidence with accountable risk, security, procurement, financial control and data specialists.

| Standard / report | What it covers | Proposed priority |
|---|---|---|
| ISO/IEC 27001 | Information security management | Core assurance request |
| SOC 2 Type II | Relevant trust services controls over a period | Core assurance request |
| SOC 1 Type II / ISAE 3402 Type 2 | Controls relevant to user entities' financial reporting | Core where applicable; confirm with financial controls |
| ISO 22301 | Business continuity management | Highly desirable |
| ISO/IEC 27701 | Privacy information management | Highly desirable where relevant |
| ISO/IEC 27017 and 27018 | Cloud security and public-cloud personal data protection guidance | Cloud dependent |
| ISO/IEC 20000-1 | IT service management | Desirable |
| ISO/IEC/IEEE 12207 | Software lifecycle process alignment; engineering framework, not simply a certificate | Desirable |
| ISO 9001 | Quality management | Nice to have |

SOC reports are assurance reports, not certifications. SOC 1 and SOC 2 address different purposes. ISO 27001 certification does not demonstrate all application controls. ISO 27017/27018 and ISO 12207 are standards/guidance with different purposes from management-system certification. Do not ask for “ISO 12007” without confirming whether ISO/IEC 27001 or ISO/IEC/IEEE 12207 was intended.

Request actual scope and coverage: legal entity, product/environment, locations, assessor/accreditation, report or certificate currency, exceptions, remediation, subcontractors and complementary customer controls. Hyperscaler assurance does not automatically cover the application. Seek concrete evidence of resilience, financial integrity, and patching regardless of certificates.

Where relevant, confirm UK FCA outsourcing/resilience and EU DORA obligations, plus applicable privacy requirements, with SMEs. Do not use this pack as a compliance determination.

## Official reference starting points

- ISO/IEC 27001: https://www.iso.org/publication/PUB100484.html
- ISO/IEC/IEEE 12207: https://www.iso.org/standard/90219.html
- ISO 22301: https://www.iso.org/standard/22301
- ISO/IEC 27701: https://www.iso.org/standard/27701
- ISO/IEC 27017: https://www.iso.org/standard/27017
- ISO/IEC 27018: https://www.iso.org/standard/27018
- ISO/IEC 20000-1: https://www.iso.org/standard/70636.html
- AICPA SOC overview: https://www.aicpa-cima.com/news/article/become-a-soc-er-player-and-win-at-risk-management
- FCA outsourcing and operational resilience: https://www.fca.org.uk/firms/outsourcing-and-operational-resilience
- DORA: https://eur-lex.europa.eu/eli/reg/2022/2554/oj

These links are reference starting points, not proof of vendor compliance.
