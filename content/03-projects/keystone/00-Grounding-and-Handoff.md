# Grounding and handoff

## Copilot — internal source grounding

Act as an evidence-focused architecture analyst. Use only the attached or accessible approved internal documents for the record keeper transformation and vendor screening. Create a lightweight fact pack covering:

- Current business and technology context, existing architecture direction and constraints.
- Three concurrent delivery streams; their confirmed scope, timescales, dependencies and unknowns.
- Data access, CX, capability boundaries, continuity and migration issues.
- Vendor assessment findings, existing RAG ratings, evidence and unanswered questions.
- Known enterprise security, data, risk and assurance requirements (distinguish established policy from proposals).
- Decisions already taken versus decisions still required.

For each material fact, give its source (document/section/page where available), status (confirmed, vendor asserted, assumption, unknown) and materiality. Do not infer missing data or silently resolve contradictions. Output concise bullets and tables, not lengthy prose. Do not alter source documents. Flag any content requiring redaction before using it in another approved tool.

## Opus — receive and challenge

Use the supplied approved context pack and evidence summary as the starting point for analysis. Treat them as inputs, not authority to assume unverified claims. Challenge hypotheses, competing options, failure scenarios and evidence gaps. Keep confirmed facts separate from proposed decisions. For each recommendation give a short rationale, trade-off, dependencies and what would disprove it. Return only material changes and decision questions; avoid a wholesale rewrite.

## Copilot — apply accepted changes

Use the original internal documents as the source of truth. Apply only recommendations explicitly accepted by the reviewer. Preserve the document's structure, RAG conventions and wording wherever possible. Use short questions and targeted table rows. Identify each change and its source/reason, flag unresolved conflicts, and return a reviewable redline or proposed edits rather than silently accepting model-generated claims.

## Handoff template

| Item | Content |
|---|---|
| Task and scope | |
| Source document / section | |
| Evidence / fact | |
| Status | Verified / vendor asserted / assumption / unknown |
| Existing assessment | |
| Proposed change | |
| Rationale / risk | |
| Owner or decision needed | |
| Disposition | Accept / reject / defer / investigate |

Keep the handoff within approved data-handling boundaries; redact or summarise where required.
