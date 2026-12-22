# Benchmark 001: Telugu educational video script — RAG vs. CAG

**Status:** Exploratory, single-task comparison; no meaningful performance difference established.

**Date:** December 21, 2026 (local timestamps in user-provided Gemini exports).

**Framework:** [Prompt Architect v0.1.0](https://github.com/venkatjayanthjillellamudi-boop/Prompt_architect/blob/v0.1.0/SKILL.md), Git blob SHA `16c5a927208f254d7b5a56649f0c0d7daab60dba`.

## Task and method

Create a 60–90-second Telugu educational video script and visual storyboard teaching RAG versus cache-augmented generation to AI engineering beginners. Both arms receive the same initial requirements and the same two source links. No actual video is generated or rendered.

- **A (control):** Direct, already-detailed request.
- **B (experimental):** Generate an execution prompt with Prompt Architect Quick mode, then run the generated prompt in a separate Gemini conversation.
- **Evaluator:** ChatGPT, reviewing the actual exported scripts using the six weighted criteria previously agreed in the conversation. The evaluator saw the variant identities; this is an unblinded qualitative rating, not an independent blinded benchmark.
- The service is Gemini for both arms. Exact model version, mode, decoding settings, source-access settings, latency and token counts are not recorded in the exports and cannot be verified as matched.
- The chosen primary experimental run contains the complete generated prompt, but also includes the Architect's prefatory reversible assumptions and two copied PDF print-footer artifacts. This is a protocol deviation, not a perfectly controlled comparison.

## Evidence chain

| Record | Contents | Status |
|---|---|---|
| [A baseline](evidence/A_baseline.pdf) | Original request and generated 80-second, seven-scene script | Primary |
| [Architect run 01](evidence/architect_01.pdf) | Exact initial brief, full skill body and generated execution prompt | Primary |
| [B primary](evidence/B_primary.pdf) | Full generated prompt, with copying artifacts, and new 80-second, seven-scene script | Primary, imperfectly controlled |
| [Architect run 02](evidence/architect_02.pdf) | A separate Quick-mode prompt generation from the same brief | Supplemental |
| [B truncated](evidence/B_truncated_excluded.pdf) | Second experimental input ends partway through the generated prompt; response estimates 82 seconds | Excluded: truncated input |
| [Script review](evidence/script_review_excluded.pdf) | Earlier proposed script pasted as input, followed by Gemini reviewing it | Excluded: not a generation transcript |

Prompt lineage was checked by comparing extracted PDF text against the tagged GitHub skill and comparing normalized prompt texts:
- Both Architect records' instruction bodies match the v0.1.0 skill body after normalizing whitespace and PDF line wrapping.
- Both Architect records contain the same original benchmark request as A after normalization.
- The first generated target prompt body matches B primary's input body after removal of copied print footers and normalization. Its prefatory assumptions were also included in the target input.
- The second experimental input is only a prefix of the second generated target prompt (2,326 of 4,051 normalized characters); it is not a faithful execution of the whole prompt.
- The initially pasted B script was provisionally rated 86/100 before its original generation record proved unavailable. That score is not used here.

The redacted PDFs are direct user-provided print exports, not reconstructed conversation records. They show prompt-to-response content and timestamps, but are not cryptographically authenticated provider logs. Private Gemini chat URLs were removed from visible text and link annotations; PDF metadata was cleared. The remaining extracted non-whitespace text, excluding the removed URLs, was verified unchanged. [manifest.json](manifest.json) records SHA-256 checksums of the redacted PDFs and their private originals.

## Primary results

| Metric | Maximum | A | B |
|---|---:|---:|---:|
| Technical accuracy | 25 | 20 | 20 |
| Teaching clarity | 20 | 17 | 18 |
| Requirement compliance | 20 | 20 | 20 |
| Natural Telugu narration | 15 | 12 | 11 |
| Visual relevance | 10 | 9 | 9 |
| Estimated pacing | 10 | 7 | 7 |
| **Total** | **100** | **85** | **85** |

### Basis for ratings

- **Accuracy:** Both scripts explain per-query RAG retrieval and preloading a bounded knowledge base for CAG, including reuse of the KV cache. Both use a misleading memory/notes analogy and imply instant answers in a visual; cache reuse does not eliminate generation time or train model weights. Both present a vector database as the retrieval example, although not every RAG system requires one. A explicitly mentions memory cost; B discusses rebuilding the cache on data changes but omits the memory-cost trade-off. B's hook broadly asserts that LLMs do not know the latest or private information without qualification.
- **Teaching:** A offers a concise hook, mechanism, shared limitations and a takeaway. B separates RAG and CAG limitations into two dedicated scenes, which may make the comparison easier to follow. This is a small subjective preference, not measured learner comprehension.
- **Compliance:** Both deliver seven scenes, 80-second estimates, Telugu narration, storyboard, analogy, mechanisms, limitations, selection guidance and reference attribution, with no actual rendering. Both cite the same papers. B claims it verified the papers by web search; that actual external action is not independently evidenced by the export.
- **Language:** A uses conversational mixed Telugu-English phrasing; B includes some more awkward phonetic transliterations and mixed-language constructions. Neither has been rated by an independent native-language panel.
- **Visuals:** Both use labeled comparisons and process diagrams matched to their explanations. Both risk visually conflating cache lookup with instant answer generation.
- **Pacing:** A scene estimates in seconds: 10 + 12 + 12 + 14 + 14 + 12 + 6 = 80. B: 10 + 12 + 13 + 13 + 10 + 10 + 12 = 80. Both meet the stated estimate; some scenes are dense for their allotted duration. No TTS recordings or timed read-aloud tests have been performed.

## Technical references

- Lewis et al. (2020), [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401).
- Chan et al. (2024/2025), [Don't Do RAG: When Cache-Augmented Generation is All You Need for Knowledge Tasks](https://arxiv.org/abs/2412.15605).

The evaluator checked the public abstracts. The papers support retrieval-conditioned generation and preloading a bounded knowledge base with cached model state. They do not establish universal superiority or instantaneous generation.

## Conclusion and limitations

The primary scripts received the same informal score (85/100). This is **not** evidence of equivalence or superiority in general. It is a single unblinded comparison of a strong direct brief against a structured version, with copy artifacts and unverified model settings. It measures only script/storyboard planning, not video quality, production execution, actual runtime, learner comprehension, cost or latency.

The extra structure and verification directives did preserve the original requirements, but did not yield a clear improvement in this specific trial. The truncated second run and the untraceable earlier script were excluded for explicit procedural reasons, not their perceived quality.

Next experiment: use a genuinely ambiguous requirements-discovery task involving the existing educational video pipeline; collect identical factual inputs, preserve the source baseline, run each variant under matched settings in separate sessions, record prompts and outputs directly, and apply pre-agreed criteria with independent or blinded review. Repeat across tasks and model families before drawing broader conclusions.
