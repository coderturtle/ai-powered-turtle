# Record keeper transformation — working pack

Two related tasks for the work machine: executive architecture strategy and lightweight technology vendor screening.

## Which tool, and why?

| Task | Recommended tool | Reason |
|---|---|---|
| Find and extract facts from approved internal documents | Enterprise Copilot | Ground the work in existing organisational material and retain source references. |
| Review and amend existing assessment documents | Copilot | Preserve the author's format, questions and RAG structure; suggest concise changes. |
| Develop strategic architecture and compare options | Claude Opus | Explore alternative designs, trade-offs, cross-stream dependencies and counterarguments. |
| Independently challenge vendor findings and assumptions | Opus | Test reasoning, not just coverage; identify false confidence and potential disqualifiers. |
| Draft and polish executive briefing and slide | Copilot | Turn the agreed narrative into the organisation's working Word/PowerPoint format. |
| Final critical review | Opus | Review for contradictions, unsupported conclusions and weak executive decisions. |

This is a recommended division of labour, not a benchmark of particular model versions. Either can do much of the work. Use only enterprise-approved environments and permitted data transfers. Do not copy confidential vendor materials, customer data or internal documents to an unapproved Claude service. Use sanitised, source-referenced extracts or fictionalised descriptions when required; keep sensitive detail and original documents in the approved environment. If Opus is unavailable or not approved for a task, run the challenge in a separate Copilot session.

## Suggested review sequence

1. **Copilot — ground:** Attach the existing architecture and data/security assessments, any internal architecture principles, current contingency asks and capability maps. Extract facts, unknowns, source references and original ratings. Do not modify the source documents yet.
2. **Opus — reason:** Use the approved context and fact pack to challenge the three-stream strategy (strategy Prompts A/B) and vendor assessment (vendor Prompt 4).
3. **Copilot — revise:** Run vendor Prompts 1–3 against the documents. Incorporate only agreed, material recommendations. Use strategy Prompt C to draft the 1–2 pager and Prompt D for the slide.
4. **Opus — challenge:** Run strategy Prompt E and a final vendor review against the amended drafts, not the original model's rationale alone.
5. **Human — decide:** Resolve conflicting recommendations, confirm ratings, validate risk/certification requirements with SMEs, and approve executive materials.

There is no need to run every prompt if time is short. For a first pass: vendor Prompts 1/2, strategy Prompts A/B/C, then independent challenge.

## Folder contents

- **01-Architecture-Strategy/** — strategic context and five prompts for the three delivery streams, options, 1–2 pager, one slide and independent challenge. The routing guide adapts the original Copilot-oriented pack to a Copilot/Opus workflow.
- **02-Lightweight-Vendor-Review/** — concise prompts to improve both current reviews, an independent challenge prompt, RAG/evidence rules and a provisional assurance shortlist.
- **00-Grounding-and-Handoff.md** — copy/paste handoff instructions to maintain traceability across tools.

## Design constraints

- Keep executive materials to 1–2 pages and one slide.
- Preserve the existing vendor review format; add only questions that affect selection or material risk.
- No unsupported vendor capabilities, scores, estimates, compliance claims or delivery commitments.
- Distinguish vendor assertion, evidence, architectural hypothesis and business/risk decision.
- The six-month failure scenario is a planning hypothesis; minimum viable business scope requires validation.
- Technology screening is not formal security, data, risk or procurement approval.
