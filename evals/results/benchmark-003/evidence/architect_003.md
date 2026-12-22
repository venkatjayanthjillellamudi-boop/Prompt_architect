# Benchmark 003 — Prompt Architect discovery and generated prompt

- **Task:** AI product design and requirements discovery for an original physics-based learning game teaching LLM evaluations and security.
- **Provider:** Gemini (exact model and settings not recorded).
- **Mode:** Discover, as identified in the first pasted response.
- **Evidence type:** Two user-pasted responses reproduced from this conversation; not an independently authenticated Gemini export. The native skill selector, exact installed skill version, actual submitted prompt text, and activation state have not been independently verified.
- **Prompt provenance:** Input and clarification text below reproduce the benchmark facilitator's instructions. The actual Gemini messages were not supplied verbatim separately. The user-pasted output text is preserved; additional evidence may be collected later.
- **Status:** Generated prompt only. Enhanced final product plan not yet collected or scored.

## Intended original request

```text
I want to build a game-based learning app,
starting with LLM evaluations and security.

The game should use interactive physics-based
challenges where players learn a concept and
apply it to realistic AI engineering problems.

Help me design the product. Ask questions
if needed. Provide a plan, not code.
```

## Prompt Architect response 1 — Discovery (user-pasted)

### Confirmed Brief

- **Goal:** Design a game-based learning app focused first on LLM evaluations and security, using interactive physics-based challenges to teach concepts and apply them to realistic AI engineering problems.
- **Deliverable requested:** Product design plan (no code) and clarifying questions as needed.
- **Mode:** Prompt Architect (`Discover` — asking the highest-impact questions first, with sensible defaults).

### Open Questions (Prioritized)

1. **Primary audience & mastery bar:** Who is the initial player (junior engineers, ML/AI practitioners, security teams, or students), and should puzzles prioritize intuitive mechanics or realistic failure modes (e.g., judge bias, prompt injection, data poisoning)? *(Default: practicing software/AI engineers who want intuition plus real trade-offs.)*
2. **Surface & physics feel:** Will this launch as a desktop web app, mobile, or both, and do you want deterministic 2D mechanics (routing, constraints, containment) or sandboxed simulations? *(Default: responsive desktop web with deterministic 2D mechanics.)*
3. **Scope & plan depth:** Should the plan stay at a crisp MVP spec (core loop, 4–6 starter levels, metrics) or include monetization, telemetry, and curriculum expansion? *(Default: MVP-first product plan with a clear V1 expansion path.)*

### Initial Product Plan (Draft)

#### 1. Core Concept & Physics Metaphors

Map abstract reliability/security concepts to legible spatial constraints without pretending physics replaces real evals:

- **Eval suite design (Coverage vs. Drift):** Balancing test "mass" across slices, tolerances, and edge-case traps so a system holds equilibrium under distribution shift.
- **LLM-as-a-Judge calibration:** Tuning springs/dampeners to represent rubric thresholds, position bias, and variance bands.
- **Prompt injection containment:** Routing untrusted inputs through barriers, isolation chambers, and allow-listed gates so payloads cannot reach privileged actuators.
- **Tool & agent guardrails:** Rate/budget tensioners and blast shields that contain runaway loops or unauthorized side effects.

#### 2. Learning Loop (Per Level)

1. **Micro-brief:** One failure mode and the concrete engineering trade-off.
2. **Physics puzzle:** Adjust constraints/routing and run a deterministic simulation to observe failure modes.
3. **Engineering transfer:** Map the winning configuration onto a realistic scenario (e.g., picking assertions, red-team cases, or permission boundaries) with immediate diff feedback.
4. **Post-mortem card:** Why the naive setup broke and what metric/invariant catches it in production.

#### 3. MVP Curriculum (6 Starter Levels)

- **Evals (1–3):** Slice coverage & blind spots; rubric noise & judge agreement; regression thresholds vs. flakiness.
- **Security (4–6):** Indirect prompt injection isolation; tool-call least privilege; multi-turn jailbreak containment.

#### 4. Success Signals & Risks

- **Product signals:** Level completion rate, retry-to-solve ratio, and transfer-task accuracy on first try.
- **Design risks:** Metaphor drift (players mastering physics tricks without learning eval/security invariants) and stale threat/eval framing.

---

## Intended clarification reply

```text
1. Beginner AI engineers and FDE candidates who
   understand basic LLM concepts. Aim for
   3–5-minute learning sessions that connect
   intuition to realistic engineering problems.

2. Browser-first, responsive 2D game with an
   original visual identity. Deterministic
   simulations only. No paid APIs, live model
   calls or real external systems.

3. A public educational product with a manageable
   MVP. Keep enterprise and recruitment features
   outside the initial scope.

Use these requirements to produce the final
standalone product-design prompt, not the
product design itself. Do not write code.
```

## Prompt Architect response 2 — Generated prompt (user-pasted)

Assumptions carried from the brief: the target assistant does not need a prescribed code stack or implementation code, and visual/telemetry metrics should be framed as design requirements rather than pre-measured baselines.

```text
Role and objective:
You are a senior product designer and AI systems educator. Produce a complete, self-contained product-design specification (no code) for a public, browser-first 2D game-based learning app focused on LLM evaluations and AI security.

Audience and session profile:
- Primary users: Beginner AI engineers and Forward Deployed Engineer (FDE) candidates who already understand basic LLM concepts (tokens, prompts, embeddings, RAG, tool calling).
- Session target: 3-5 minutes per level or micro-session, pairing spatial intuition with realistic production engineering trade-offs.

Hard constraints and non-goals:
- Output format: Product design plan only. Do not write application, simulation, or test code.
- Runtime and simulation: Browser-first, responsive 2D game using deterministic simulations only.
- External dependencies: No paid APIs, no live LLM/model calls, and no calls to real external systems or sandboxes.
- Scope: Manageable public educational MVP. Explicitly keep enterprise features (SSO, RBAC, org analytics, private deployments) and recruitment features (candidate grading, hiring pipelines, proctoring) out of the initial MVP scope.

Required deliverables:
1. Product vision and visual identity: Original 2D aesthetic, tone, HUD clarity, accessibility basics, and how the game avoids cliché "AI brain" or generic security-lock tropes.
2. Core physics-to-engineering metaphor system: Clear mappings between deterministic 2D mechanics (mass, springs, damping, routing gates, blast shields, budgets, queues) and LLM eval/security concepts. Include an explicit "metaphor limits" section documenting where physics misleads engineers and how levels counter that drift.
3. Session and learning loop (3-5 minutes): Micro-brief, physics puzzle, realistic engineering transfer task (assertions, slice definitions, red-team cases, tool-permission boundaries), deterministic feedback, and concise post-mortem takeaway.
4. MVP curriculum (6 starter levels):
   - Evaluations (3 levels): e.g., slice coverage vs. drift, judge noise/calibration, regression thresholds vs. flakiness.
   - Security (3 levels): e.g., indirect prompt injection containment, tool least-privilege boundaries, multi-turn jailbreak/escalation containment.
   For each level, specify the failure mode, physics mechanic, engineering transfer artifact, and win/fail conditions.
5. Progression, UX, and telemetry: Level flow, hint/replay structure, client-side or lightweight public progress tracking, and MVP product health metrics (completion rate, retry-to-solve ratio, transfer accuracy).
6. Scope boundaries and V1 expansion path: Explicit MVP exclusions (enterprise, recruitment, live-model sandboxes) and prioritized post-MVP tracks.

Design and execution rules:
- Ground every recommendation in deterministic, offline-capable mechanics; do not assume hidden LLM judges or live telemetry backends.
- Distinguish confirmed requirements, reversible design assumptions, and open product decisions.
- Keep prose scannable with tables and structured sections; avoid filler.

Verification and completion criteria:
- Every level fits a realistic 3-5 minute target without hand-waving the engineering transfer step.
- Zero code blocks or implementation snippets appear in the final document.
- Every hard constraint (deterministic, no paid/live APIs, public MVP, no enterprise/recruitment in MVP) is visibly respected and audited.
```
