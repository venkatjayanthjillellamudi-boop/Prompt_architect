# Benchmark 003 — Discover mode: AI learning-game product design

**Date:** 2026-12-22  
**Status:** Completed one manual planning comparison. No software, physics simulations, or learner outcomes were implemented or tested.

## Goal and protocol

Evaluate the requirements-discovery and product-design capabilities of Prompt Architect on a deliberately underspecified brief for an original physics-based game teaching LLM evaluations and AI security.

The five criteria and their weights were established before receiving the primary baseline response. A preliminary Gemini experiment used both approaches in the same conversation and was excluded to avoid cross-arm context. The user then reported using a temporary chat for the primary baseline (A). A produced an initial design and asked four questions; the user was given a fixed clarification reply covering beginner AI engineers/FDE candidates with basic LLM knowledge, 3–5 minute sessions, responsive browser-first 2D original visuals, a small public educational MVP, and deterministic simulated scenarios without live/paid APIs or real external systems. A returned a final plan.

The architecture step produced three grouped discovery questions and a provisional plan. The facilitator supplied a clarification reply based on the same intended constraints and asked for a standalone prompt, not implementation. The user supplied the generated prompt. A distinct temporary chat was reported for B execution; the user attached the resulting text. Exact Gemini model ID, generation settings, full context, actual inputs, automatic skill activation and installed skill version were not independently captured. Intended inputs are included, not represented as verified original Gemini messages.

## Evidence

| Artifact | Contents |
|---|---|
| [A_baseline_003.md](evidence/A_baseline_003.md) | User-pasted initial baseline answer/questions and final baseline plan, plus intended inputs. |
| [architect_003.md](evidence/architect_003.md) | User-pasted discovery answer/questions and the complete generated prompt, plus intended inputs. |
| [generated_prompt_003.txt](evidence/generated_prompt_003.txt) | Standalone prompt copied from the user-pasted architecture response. |
| [B_enhanced_003.txt](evidence/B_enhanced_003.txt) | Enhanced plan copied byte-for-byte from the user's uploaded plain-text attachment. |

A and the architecture record were previously saved as manually assembled transcripts; the user reported that temporary-chat export was unavailable. The exact standalone prompt matches the generated prompt block in the architecture transcript. This establishes internal consistency of the collected record, not a verified match to the actual submitted Gemini input or a verified native selector invocation. Unlike Benchmark 002, there are no original PDF exports or version-parity evidence in this trial. The earlier same-conversation pilot is excluded from scoring; the user-pasted non-temporary initial design is not included as primary evidence. [manifest.json](manifest.json) records evidence origin and hashes. [SHA256SUMS](SHA256SUMS) contains checksums for the packaged evidence and reports.

## Scoring (manual, unblinded)

Scores represent ChatGPT reviewer judgment, not measured learner performance or an independent blind evaluation. Anchors: zero = absent or unusable; approximately half = partial coverage with major omissions; about three-quarters = useful coverage with notable gaps; full credit = comprehensive and proportionate for a planning-only task. No criteria weights were changed after the primary baseline.

| Criterion | Weight | A | B | Delta | Reasoning |
|---|---:|---:|---:|---:|---|
| Requirements discovery | 25 | 20 | 19 | -1 | A asks four direct questions on audience, platform, distribution and live model use; B asks three grouped questions spanning audience/mastery, surface/physics and scope/depth, but does not directly settle distribution or no-live-model requirements and drafts a plan before finishing discovery. B marks six levels and named prerequisite topics as confirmed in the final plan although these were design choices beyond the user's initial requirements. A also proposes a larger scope without confirming a level count. |
| Educational effectiveness | 20 | 16 | 19 | +3 | A provides strong concept cards, physics-to-engineering Diff Receipts, debriefs and a comprehension target, though it does not require players to construct or choose a transferable engineering artifact every level. B explicitly requires a 90-second engineering-transfer task, defines transfer artifacts per level, tracks first-pass accuracy before hints, and names metaphor limits. Neither has actual learner evidence; a transfer score is not proof of real-world competence. |
| Gameplay and technical design | 25 | 20 | 22 | +2 | A provides the seeded fixture engine, visible/held-out splits, two worlds, meaningful budget stars, retry/replay and persistence. B provides six original level designs with failure mode, mechanic, artifact and win/fail criteria, accessibility choices including keyboard and reduced-motion support, and explicit scope/assumption sections. B's fixed timestep, thresholds, metaphor physics and exact timing are proposals, not measured engineering results; the phase clock reaches 5:00 despite claiming approximately 240 seconds and the three-phase ledger has different durations. |
| Security and testability | 20 | 17 | 17 | 0 | A has fixed holdout verification, explicit exclusions for real external systems and arbitrary code editors, and benign/adversarial trade-offs. B has six per-level win/fail contracts, simulated permission boundaries, explicit positive/negative behavior, a no-API scope audit, and seeded replay. B's fixture suite does not explicitly require a separate holdout split; delimiter/provenance metaphors must not be mistaken for enforceable security, and arbitrary thresholds (e.g. 80% of healthy runs) need justification. Neither includes executable test cases or verifies actual isolation, deterministic replay or learning outcomes. |
| Simplicity | 10 | 7 | 8 | +1 | A proposes eight levels, two sandboxes and an eight-week launch, but includes a useful two-rig vertical slice and phased roadmap. B reduces the proposed launch to six levels, no account wall and local persistence, but adds novel simulation rules and commits to a level count before scope confirmation; unlike A it lacks a staged implementation roadmap or minimal validated vertical slice. |
| **Total** | **100** | **80** | **85** | **+5** | B has stronger instructional and scenario specification. A remains stronger in direct discovery of practical deployment decisions and has a clearer build roadmap. |

## Specific observations and weaknesses

1. The main practical improvement in B is the explicit transfer from each physics puzzle to an actual engineering artifact (slice predicates, calibration spec, regression policy, provenance boundaries, permissions, or stateful escalation rules). A's Diff Receipt is a useful explanatory bridge but does not consistently require an active transfer task.
2. The architecture step correctly classified the request as a design plan, grouped consequential questions, and generated a standalone plan-only prompt. It also produced a provisional plan while it was supposed to discover requirements and author a prompt. That is a fidelity issue and should not be hidden.
3. The generated prompt imposes six starter levels and presumes specific foundational topics (tokens, embeddings, RAG, tool calling) without explicit confirmation. The final B plan labels them confirmed. Future revisions should label such choices reversible and ask only where they change the MVP.
4. A's deterministic preview/holdout fixture design and two-rig milestone are worth retaining. B provides stronger level acceptance criteria, but needs precise scoring thresholds, separate held-out transfer cases, and a simulation test plan for known outcomes, benign requests, forbidden operations and deterministic replay.
5. Both plans use hypothetical security failure metaphors. No real systems, tools, credentials, payload execution or model calls are part of the proposed MVP. Simulated success must not be presented as production security certification. Neither response establishes real-world correctness or a deployed product.
6. The B plan has a five-minute schedule despite an approximately four-minute statement and a different initial phase budget. Reconcile the time contract, use one playable vertical slice to validate actual pacing, and define conceptual mastery before expanding levels.

## Interpretation

B scores 85/100 versus A at 80/100 (+5 points) under this one unblinded review. This is a preliminary observation, not a statistically validated gain, proof of general superiority, native skill installation proof, or evidence of better retention or production security. A and B differed in conversational structure and clarification phrasing, and actual model parity and prompt parity are unverified. B adds an architecture generation step. No latency, token cost, implementation work, real learner outcomes, or external review was measured. The score for discovery is one point lower for B: more structure did not make its interview automatically better.

Recommended follow-up: retain the original visual learning concept, evaluate a one- or two-rig deterministic playable slice with actual beginners, specify ground-truth fixture outcomes and a genuinely held-out transfer assessment, then expand curriculum only after the learning loop and accessibility pass. For Prompt Architect itself, confirm release version and native invocation, archive exact A/B inputs and output exports or timestamped screenshots, and repeat across several tasks with a blinded independent score. Separate discovery quality from final artifact quality and compare against a matched-information baseline.
