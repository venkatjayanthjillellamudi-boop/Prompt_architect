# Benchmark 002 — Project separation and engineering planning

**Date:** 2026-12-22  
**Skill:** Prompt Architect v0.1.0, [tagged SKILL.md](https://github.com/venkatjayanthjillellamudi-boop/Prompt_architect/blob/v0.1.0/SKILL.md)  
**Status:** One completed, manually reviewed planning comparison; no migration executed.

## Goal and protocol

Test whether Prompt Architect in Quick mode improves a practical engineering plan for separating an existing Telugu educational video pipeline from a historical video pipeline. The shared brief was built from the author's WSL file inventory, import scan, path scan, and JSON/audio artifact references. Neither arm was requested to modify files, run the pipeline, or inspect the repository beyond the supplied facts.

- **A:** Submit the original project brief directly to Gemini.
- **Architecture step:** Submit identical brief plus the released Prompt Architect instructions, requesting Quick mode and a prompt only.
- **B:** Submit the resulting standalone prompt to a distinct Gemini conversation; evaluate the resulting plan.
- **Review:** Use the five previously agreed dimensions, each worth 20 points. A ChatGPT reviewer manually assigned the scores after reading the outputs, knowing the treatment; individual scores are judgment-based, not calibrated or blinded.

The PDF exports show separate conversations and displayed timestamps on 2026-12-22 (A: 11:25 AM; architecture: 11:28 AM; B: 11:29 AM). Exact Gemini model identifier, settings, other context and skill activation state are not recorded.

## Evidence and integrity

| File | Contents |
|---|---|
| [A_baseline.pdf](evidence/A_baseline.pdf) | Original brief and baseline plan (3 pages) |
| [architect_01.pdf](evidence/architect_01.pdf) | Quick-mode request, pasted skill, original brief, and generated standalone prompt (4 pages) |
| [B_enhanced.pdf](evidence/B_enhanced.pdf) | Generated prompt submitted to Gemini and resulting enhanced plan (4 pages) |

Three text comparisons passed against extracted source exports after removing page furniture, normalizing whitespace and discretionary soft hyphens, and separating the prompt/response delimiters and code fence:

1. Original brief in A equals the original brief in the architecture step.
2. Pasted skill, from its name field through the end of its instructions, equals the tagged v0.1.0 SKILL.md (Git blob `16c5a927208f254d7b5a56649f0c0d7daab60dba`; opening YAML delimiter omitted in comparison).
3. Generated standalone prompt in the architecture response equals B's submitted prompt.

These checks demonstrate textual provenance, not native skill invocation, not proof of verbatim whitespace/layout across chat surfaces, and not proof that the model internally followed every instruction. The architecture export contains the skill text pasted explicitly; there is no installation screenshot or evidence of a native skill selector. All three exports are included; none are excluded. Their private chat URLs and link annotations were removed and PDF metadata cleared for public distribution. Extracted text of each redacted copy matches its original after removing only private chat URLs and normalizing whitespace. Original and published SHA-256 hashes are recorded in [manifest.json](manifest.json); [SHA256SUMS](SHA256SUMS) checks the published package contents.

## Results (manual, unblinded review)

Score interpretation: 0 = absent or unusable; 10 = partly addressed with material gaps; 15 = substantially addressed with some important omissions; 20 = complete and actionable for the information available. Intermediate scores reflect reviewer judgment, not independent measurements.

| Criterion (20 points each) | A | B | Delta | Evidence and deductions |
|---|---:|---:|---:|---|
| Understanding existing architecture | 17 | 18 | +1 | Both map the observed education stages and historical components. B (pp. 2–3) qualifies the missing director as an inventory observation and explicitly calls for checking historical auditor wiring; both infer some stage/animation relationships not fully verified, including demo scripts. A pp. 1–2. |
| Separation and dependency management | 16 | 18 | +2 | A (pp. 1–2) proposes root .env, shared loader, separate requirements and package-qualified imports; B (pp. 2–4) makes target paths, shared helpers, artifact locations, CLI contracts and environment inventories conditional. Both propose potentially unnecessary directory restructuring rather than demonstrating a minimal viable boundary. |
| Preservation of existing functionality | 15 | 17 | +2 | A (pp. 1–3) backs up state, preserves archive, isolates run data and suggests resuming failed stages. B (pp. 2–3) additionally keeps old entrypaths/module names until compatibility is verified and checks state readers/writers before moving. Neither defines a tested restoration/rollback procedure or proves history is unchanged. |
| Testing and migration safety | 12 | 13 | +1 | A (p. 2) explicitly proposes a historical fixture and per-environment smoke test. B (pp. 2–4) adds inspection gates, schema checks, and planned/implemented/verified distinctions, but its tests are generic. Neither defines an adequate pre-change recorded baseline, specific negative/failure cases, precise regression assertions, or a validated rollback test. |
| Documentation and maintainability | 18 | 18 | 0 | A (pp. 2–3) provides environment mapping, stage-by-stage flow, troubleshooting table and practical failed-stage triage; B (pp. 3–4) provides a README outline, diagnostic matrix and pre-execution checklist. Both are useful; neither verifies exact commands or documents a full tested handoff. |
| **Total** | **78** | **84** | **+6** | B is stronger on uncertainty handling, dependency gates and compatibility in this review. |

## Interpretation

- B scored six points higher in this one review. The baseline is already detailed and useful, including a concrete historical fixture proposal and failed-stage resume guidance. B is more cautious about unresolved dependencies, data paths, backwards compatibility and verification states.
- Neither plan constitutes completed engineering work. No file moves, imports, environment freezes, API calls, regression tests, audio/video renders, or rollback runs were executed or verified as part of this comparison.
- The generated prompt made the distinction between confirmed inventory observations and unknowns explicit, but still suggested a broader directory layout than needed and used wording implying a requirements file did not exist where the inventory alone was inconclusive. B qualified the inventory limitation in its documentation outline.
- The reviewer recommends keeping the existing history scripts and archived files in place, documenting the existing stage contracts, recording a reproducible baseline, and adding only the minimum education orchestration/path changes needed, then testing before considering moves. This recommendation is a post-review judgment, not part of either Gemini output.
- This is a preliminary single-pair signal, not a statistical estimate, an independently graded score, proof of generalized superiority, equivalence, native skill compatibility, or a claim of production readiness. The B prompt is longer, and the workflow adds a generation step. Latency, cost and exact model/context parity are unknown. No repeated trials or blind external review were performed.

## Follow-up test

Repeat with the uploaded skill on a supported agent, capture installation/activation, exact version, same original brief, skill invocation transcript and fresh execution with automatic skill use disabled. Record model/settings where exposed. Use blinded independent scoring and multiple representative tasks; measure total workflow cost/time. Separately verify the chosen implementation against a pre-change baseline, normal and failure cases, historical regression assertions and rollback rehearsal.
