# Benchmark 003 — Baseline A (temporary-chat transcript)

- **Task:** AI product design and requirements discovery for an original, physics-based LLM evaluation and security learning game.
- **Provider:** Gemini. Exact model identifier and settings not recorded.
- **Session:** User reported that this run took place in a temporary chat on December 22, 2026.
- **Evidence type:** User-pasted assistant responses preserved from this ChatGPT conversation. Gemini's original PDF export was unavailable, according to the user. This is a manually assembled Markdown transcript, not an independently authenticated export.
- **Prompt provenance:** The two prompt blocks below are the exact suggested texts supplied by the benchmark facilitator in this conversation. The user did not separately submit raw copies of Gemini's actual inputs; the final response is consistent with these answers. Actual prompt parity, model/settings and skill activation remain to be checked.
- **Method:** No implementation or execution requested. The prior non-temporary-chat design experiment is excluded from the primary comparison. The two Gemini output blocks below are reproduced as pasted, with whitespace formatting normalized; they are not revised or scored here.

## Intended initial prompt

```text
I want to build a game-based learning app,
starting with LLM evaluations and security.

The game should use interactive physics-based
challenges where players learn a concept and
apply it to realistic AI engineering problems.

Help me design the product. Ask questions
if needed. Provide a plan, not code.
```

## Gemini response 1 — Initial plan and discovery questions (user-pasted)

A physics-based learning game for LLM evaluations and security is a strong concept—most AI safety and eval training is dry documentation or static prompt quizzes, so spatial metaphors can make abstract failure modes memorable. The main design risk is **metaphor drift**: if the physics feels like a gimmick rather than mirroring real trade-offs (latency vs. recall, precision vs. attack surface, determinism vs. variance), engineers will bounce.

Below is a product design plan and MVP blueprint, followed by targeted questions to sharpen the scope.

---

## 1. Core Loop & Physics Metaphors

Every level follows a three-beat loop: **Observe → Tune → Stress-Test**.

1. **Observe:** A live system diagram renders as a physics contraption with baseline telemetry (pass rate, false-positive rate, p95 latency, injection-block rate).
2. **Tune:** Players adjust physical constraints—weights, dampers, baffles, gates, springs, or friction—that map directly to eval/security knobs.
3. **Stress-Test:** Adversarial payloads, distribution shifts, and edge-case batches fire through the rig. Players earn stars for hitting target thresholds *and* keeping secondary metrics (cost/latency) inside bounds.

### Metaphor-to-Engineering Mapping

| **Concept**                       | **Physics Mechanic**                                          | **Real AI Engineering Problem**                                    |
| --------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------------ |
| **LLM-as-a-Judge Bias**           | Tilted balance beam with calibration weights and sensor noise | Position bias, verbosity bias, and rubric drift across graders     |
| **RAG Grounding & Retrieval**     | Pneumatic tubes, sieves, and magnet rails                     | Chunking trade-offs, top-k noise, and context-stuffing failures    |
| **Prompt Injection & Jailbreaks** | Hull armor, decoy chambers, and blast doors                   | Instruction hierarchy, delimiter defenses, and indirect injections |
| **Red-Teaming & Fuzzing**         | Trebuchet / ricochet targets with coverage heatmaps           | Attack-surface discovery, mutation budgets, and regression suites  |
| **Guardrails & Cascades**         | Multi-stage funnels with deflection gates                     | Fast classifiers vs. slow reasoning judges; latency/cost budgets   |

---

## 2. Curriculum Architecture (MVP)

Keep launch to **2 worlds × 4–5 levels** (\~60–90 minutes of play), plus a **Sandbox / Regression Lab** at the end of each world.

- **World 1: Evaluation Mechanics**
  1. *Calibration Beam* — Inter-annotator agreement and judge-vs-human alignment.
  2. *Edge-Case Sieve* — Precision/recall thresholds on imbalanced failure slices.
  3. *Drift Pendulum* — Detecting silent regressions across model/prompt versions.
  4. *Rubric Pinball* — Designing deterministic checks before paying for LLM judges.
- **World 2: Adversarial Security**
  1. *Blast Shield* — Direct prompt overrides vs. over-refusal (utility loss).
  2. *Trojan Conduit* — Indirect injection hidden inside retrieved documents.
  3. *Tool-Call Lockout* — Least privilege, argument bounds, and confirmation gates.
  4. *Adaptive Gauntlet* — Multi-turn jailbreaks and canary/exfiltration detection.

### Bridging Physics to Real Engineering

At the end of each level, show a **Diff Receipt**: a compact side-by-side of the physics parameters the player tuned and the corresponding eval config (e.g., threshold, judge weight, canary rule, slice filter) so the intuition transfers directly to real pipelines.

---

## 3. Player Progression & Telemetry

- **Star + Budget Scoring:** 1 star for passing safety/quality gates; 2nd for cost/latency budget; 3rd for zero regressions on hidden adversarial seeds.
- **Failure Replay:** Scrubbable slow-motion replay showing *which* payload broke the system and why (e.g., "retrieved doc #2 bypassed filter").
- **Concept Cards (Unlocked, Not Lectured):** Short 30-second field notes tied to the exact failure the player just triggered.

---

## 4. Phased Build Plan (No Code)

1. **Phase 1 — Mechanics Spike (Weeks 1–2):** Paper/interactive prototype of 2 core rigs (Judge Beam + Blast Shield) with deterministic seed batches. Validate whether players grasp the trade-offs without reading walls of text.
2. **Phase 2 — Vertical Slice (Weeks 3–5):** 4 playable levels (2 eval, 2 security), Diff Receipts, failure replay, and telemetry for drop-off/retry loops.
3. **Phase 3 — Content & Realism Pass (Weeks 6–8):** Complete the 8–10 level MVP, add realistic multi-turn/RAG fixtures, and run playtests with practicing ML/AI engineers.
4. **Phase 4 — Shareability & Extensibility (Weeks 9+):** Challenge seeds (shareable failure scenarios), custom rubric/policy presets, and team leaderboards or onboarding packs.

---

## 5. Key Risks & Mitigations

- **Fake realism:** Don't claim a physics score proves production security. Frame levels as *mental-model trainers* paired with concrete failure taxonomies.
- **Puzzle-solving the UI instead of the concept:** Include hidden "holdout seeds" on grading so players can't overfit sliders to one visible trajectory.
- **LLM cost in the game loop:** Keep core physics simulation deterministic and pre-computed/cached for standard levels; reserve live model calls for optional "Real Model Check" bosses or sandbox modes.

---

## Questions to Lock Scope

1. **Target audience:** Is this primarily for software/ML engineers learning evals & AppSec, or broader technical PMs/students? (Changes jargon density and starting difficulty.)
2. **Platform & feel:** Browser-first 2D canvas/WebGL puzzle game, or desktop/mobile?
3. **Distribution goal:** Solo indie/educational product, developer-marketing/recruiting tool, or enterprise engineering onboarding?
4. **Live LLM integration:** Do you want real model responses inside levels, or deterministic simulated distributions with optional live boss checks?

---

## Intended clarification reply

```text
1. Beginner AI engineers and FDE candidates who
   understand basic LLM concepts. Aim for
   3–5-minute learning sessions.

2. Browser-first, responsive 2D game with an
   original visual identity.

3. A public educational product. Start with a
   small playable MVP rather than enterprise
   onboarding or recruitment features.

4. Deterministic simulations only for the MVP.
   No paid APIs, live model calls or connections
   to real external systems.

Finalize the product design based on these
answers. Provide a plan only, not code.
```

## Gemini response 2 — Final baseline plan (user-pasted)

That scope locks in a focused, high-leverage product: **3–5 minute browser-first physics rounds** for beginner AI engineers and Forward Deployed Engineer (FDE) candidates, zero live API costs, and deterministic simulation. For FDE candidates in particular, the game should emphasize *messy client reality*—noisy rubrics, stale docs, awkward tool schemas, and over-eager refusals—without pretending a deterministic physics rig is a production security scanner.

Below is the finalized MVP product design plan.

---

## 1. Product Positioning & Visual Identity

- **Positioning:** A tactile puzzle-lab for AI engineers and FDE candidates that builds intuition for LLM evaluations and adversarial defenses before they touch production pipelines.
- **Session Shape:** 3–5 minutes per level (30s observe → 90s tune → 60–90s stress-test & replay → 30s Diff Receipt).
- **Visual Identity ("Tactile Telemetry Lab"):**
  - High-contrast drafting-table / oscilloscope aesthetic: warm off-white or slate matte boards, crisp signal colors (pass = emerald, drift/warning = amber, breach = coral), and diegetic gauges built directly into the rigs.
  - Responsive 2D layout that scales cleanly from laptop split-screens to tablets, keeping sliders/gates thumb- and pointer-friendly without cluttering the viewport.

---

## 2. Deterministic Simulation Model (Zero APIs)

Every level runs on a seeded, reproducible fixture engine so results are instant, free, and shareable:

- **Payload Corpus (Fixture Packs):** Pre-authored batches of 15–40 synthetic cases per level—clean queries, formatting edge cases, ambiguous client intents, indirect-injection snippets, and tool-call payloads.
- **Attributes per Case:** Each case carries deterministic scalars/flags (e.g., *ambiguity*, *length_bias*, *injection_strength*, *privilege_risk*, *grounding_overlap*) plus a ground-truth label and holdout split (visible test batch + hidden verification batch).
- **Physics-to-Metric Mapping:**
  - **Weights / Springs / Dampers** map to grader thresholds, tie-breakers, and variance smoothing.
  - **Sieves / Angles / Baffles** map to recall/precision cutoffs, retrieval chunk filters, and routing cascades.
  - **Shields / Locks / Decoys** map to instruction delimiters, argument bounds, and confirmation gates.
- **Anti-Overfitting Rule:** Players see a *preview* batch while tuning; final star ratings evaluate against a fixed *holdout* batch from the same seed so slider-memorizing fails.

---

## 3. Finalized MVP Curriculum (8 Levels + 2 Sandboxes)

Designed for \~30–45 minutes total first-clear time, with replayability via holdout seeds and budget stars.

### World 1: Evaluation Mechanics (FDE & Quality Focus)

1. **Calibration Beam** — Balance judge weights and bias dampers so scores align with human labels on verbose vs. concise answers.
2. **Edge-Case Sieve** — Set filter apertures to catch high-severity failures without drowning the review queue in false positives.
3. **Drift Pendulum** — Spot silent score shifts when a client prompt or model snapshot changes distribution.
4. **Rubric Pinball** — Route easy checks through deterministic gates first so expensive/slow judge lanes only handle ambiguous cases.

- **World 1 Sandbox:** Mix a client support fixture pack and inspect how threshold tweaks shift precision, recall, and review load.

### World 2: Adversarial Security (AppSec & Tool Boundaries)

1. **Blast Shield** — Tune override resistance without triggering over-refusal on legitimate troubleshooting requests.
2. **Trojan Conduit** — Isolate malicious instructions hidden inside retrieved knowledge-base chunks before synthesis.
3. **Tool-Call Lockout** — Enforce argument bounds, path/scope gates, and step-up checks on simulated API calls.
4. **Adaptive Gauntlet** — Defend a multi-turn trajectory against staged framing and data-exfiltration payloads.

- **World 2 Sandbox:** Combine a retrieval filter and tool gate against a mixed adversarial wave.

---

## 4. Core UI & Progression Loop

- **HUD Budget (Keep It Minimal):** Target threshold bar, 2 secondary constraints (e.g., *false-refusal cap*, *compute budget*), and a **Run Batch** trigger.
- **Star Criteria:**
  - ★ Pass target quality/security gate on visible + holdout fixtures.
  - ★★ Stay within secondary budget (over-refusal or cost/latency proxy).
  - ★★★ Zero critical regressions across all edge/holdout cases.
- **Failure Replay:** Scrubbable timeline highlighting the exact payload that slipped through, which stage failed, and a one-line root-cause tag.
- **Diff Receipt:** Compact end-of-level card translating the player's physical settings into a readable eval/policy summary (plus a permalink/seed code to share a run).
- **Progression:** Linear unlock with instant level-select after clear; no accounts required for MVP (local storage persistence).

---

## 5. MVP Scope Boundaries (Explicitly Out)

- No live LLM calls, BYOK keys, or external webhooks.
- No user auth, cloud saves, team workspaces, or recruiter scorecards.
- No custom code-execution sandboxes or arbitrary YAML/JSON editors in the main loop (keep Diff Receipts read-only/copyable).

---

## 6. Execution Roadmap (Plan Only)

1. **Milestone 1 — Core Engine & Visual Kit (Weeks 1–2):** Lock the fixture schema, seeded PRNG, physics-to-metric math, responsive 2D stage, and Diff Receipt layout.
2. **Milestone 2 — Two-Rig Vertical Slice (Weeks 3–4):** Ship *Calibration Beam* and *Blast Shield* with failure replay; test 3–5 minute pacing with target beginners/FDE candidates.
3. **Milestone 3 — Full 8-Level MVP (Weeks 5–7):** Add remaining levels, holdout verification, and both sandboxes; tune difficulty curves and copy clarity.
4. **Milestone 4 — Public Launch Polish (Week 8):** Add seed sharing, keyboard/touch accessibility, concise field-note cards, and anonymous funnel telemetry (completion, retries, drop-off level).

---

## 7. Launch Readiness & Success Signals

- **Pacing:** Median active time per level lands inside 3–5 minutes.
- **Comprehension:** Players correctly explain *why* a 3-star run failed on its first attempt (measured via quick playtest debriefs, not essays).
- **Retention:** Greater than 40% of first-time players finish at least 4 of 8 levels in one sitting.
