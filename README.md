# Prompt Architect

**Turn a rough idea into a clear, executable, testable prompt — and stay focused on the outcome.**

Prompt Architect is a model-agnostic requirements-to-prompt workflow. It interviews you only when needed, understands existing work, resolves ambiguity and produces a prompt you can hand to an AI assistant. It does not assume that longer prompts, extra agents, or more tools make a result better. When the user authorizes execution, it also guides the assistant to maintain the agreed objective, recover from failures and verify completion.

## V2.2 — Tutor mode

Tutor mode adds an optional interactive learning session: diagnostic questions, an evidence-based skill map, Socratic practice, review and a mixed final assessment. Use “Prompt Architect, Tutor mode: teach me REST APIs.” The assistant asks one question at a time. Use “show progress”, “just tell me”, “save state” or “resume from:” to control the session. State is conversational unless you save it; prompts do not provide automatic persistence or guarantee learning outcomes.

V2.2 is unbenchmarked. Historical benchmark results below evaluate neither Tutor mode nor V2.1.

## V2.1 — execution reliability update

- Keep the original goal, acceptance criteria, verified progress, blockers and next action in a compact task record.
- Audit existing instructions and observed behavior rather than inventing missing requirements.
- Diagnose instruction conflicts, model limitations, workflow defects, tool/data constraints and evaluation failures before applying fixes.
- Stop unproductive retry strategies, preserve completed work and resume from the last verified checkpoint.
- Verify the whole deliverable against the original requirements; distinguish partial results from end-to-end success.

V2.1 is an iterative development update, not a demonstrated reliability guarantee. The published benchmark results below are from the earlier v0.1.0 framework; they are not V2.1 performance measurements.

## Quick start (no dependencies)

1. Open [SKILL.md](SKILL.md).
2. Copy the instructions starting with the `# Prompt Architect` heading into a new chat; append your request.
3. Answer relevant discovery questions, or ask for **Quick mode**.
4. Copy the resulting prompt into the assistant that will execute it, or authorize execution in the current chat. For substantial work, keep the original goal and acceptance criteria active until completion.

Example request:

> Use Prompt Architect in Discover mode. I want an agent that generates educational videos. Interview me about the goal, existing assets, and output. Generate a complete build prompt, but do not start building.

In an assistant that supports skill folders with `SKILL.md` frontmatter, install or load the skill using that assistant's documented mechanism. Manual copy/paste works without skill installation, code, API keys or a specific provider, subject to the target model's capabilities. No automatic provider integrations are included.

## Architecture

```mermaid
flowchart TD
    A[Raw idea or existing prompt] --> B[Select mode and gather context]
    B --> C{Material unknowns?}
    C -->|Yes| D[Ask focused questions]
    D --> B
    C -->|No| E[Resolve constraints and design prompt]
    E --> F[Compile objective, context, instructions, output and criteria]
    F --> G{Quality gate}
    G -->|Fix omissions| F
    G -->|Ready| H[Copy-ready prompt]
    H --> I{Execution authorized?}
    I -->|No| J[Hand off prompt]
    I -->|Yes| K[Execute against agreed objective and task record]
    K --> L{Blocked?}
    L -->|Yes| M[Diagnose cause and choose bounded recovery]
    M --> N{Credible recovery within scope?}
    N -->|Yes| K
    N -->|No| O[Preserve progress and report blocker]
    L -->|No| P{All acceptance criteria verified?}
    P -->|No| K
    P -->|Yes| Q[Deliver result and request acceptance when appropriate]
```

Tutor mode is a separate live teaching path and does not automatically generate a copy-ready prompt. One-off explanations and requests to write a tutoring prompt do not start a quiz.

The workflow explicitly separates **prompt creation**, **authorized project execution**, and **evidence of success**. Task state is maintained in the conversation or authorized existing tracker; the skill does not provide an independent runtime or persistent storage.

| Mode | When to use |
|---|---|
| Discover | You have a new idea or vague requirements. |
| Quick | You have a sufficient brief or need an immediate conditional prompt. |
| Audit | You want to diagnose and improve an existing prompt or workflow using the available evidence. |
| Tutor | You explicitly want a guided, interactive learning session. |

## What's included

- [SKILL.md](SKILL.md) — single source of truth; portable meta-prompt and optional agent skill.
- [Architecture](docs/architecture.md) — design rationale, guardrails, prompt patterns, and primary-source references.
- [Educational video example](examples/educational-video.md) — discovery through a complete execution prompt.
- [Existing software example](examples/software-improvement.md) — preservation, testing, and a concrete handoff.
- [Evaluation guide](evals/README.md) and [cases](evals/cases.json) — repeatable rubric and benchmark protocol.
- [Validation script](scripts/check_repo.py) — local structural integrity checks with no third-party dependencies.
- [Unit tests](tests/test_check_repo.py) — check the local validation utilities.

## Benchmark Results — v0.1.0 historical baseline

| Benchmark | Task | Baseline | Prompt Architect | Change |
|---|---|---:|---:|---:|
| [001](evals/results/benchmark-001/results.md) | Content generation | 85 | 85 | 0 |
| [002](evals/results/benchmark-002/results.md) | Engineering planning | 78 | 84 | +6 |
| [003](evals/results/benchmark-003/results.md) | Product design and discovery | 80 | 85 | +5 |

All scores are out of 100 under task-specific rubrics. Each benchmark includes collected output evidence (chat exports or manually collected transcripts), evaluation details, limitations, and SHA-256 integrity checksums.

These are preliminary, manually scored, unblinded single-task comparisons. Exact model/settings and other controls were not fully verified; results do not establish generalized superiority, native skill compatibility, or production readiness. The third benchmark also records a lower requirements-discovery subscore despite its higher overall score. No new comparative V2.1 result is claimed.

## Validate locally

With Python 3.10+:

```sh
python scripts/check_repo.py
python -m unittest discover -s tests -v
```

No network requests are made by these commands. Structural tests do not establish model quality. Follow the evaluation guide to compare plain requests against Prompt Architect-generated prompts on the same target model. Record model, version, outputs, ratings, and constraints. Report regressions and costs, not just averages. For V2.1, also test whether authorized multi-turn workflows preserve the original goal, recover from blockers and demonstrate actual completion.

## Quality commitments

- Ask fewer, better questions; never make up missing context.
- Use examples and structured formats when they actually help.
- Preserve hard requirements and separate assumptions.
- Define observable acceptance criteria and evidence.
- Keep security enforcement in tools/application layers, not only in prompts.
- Prefer adaptation and measured improvement over universal prompt formulas.
- Prioritize remaining acceptance criteria; diagnose before retrying, preserve verified work and report blockers honestly.

This is an evidence-informed framework, not a certified standard. No prompt guarantees factual accuracy, tool access, safe autonomy or perfect instruction following. Cross-model effectiveness must be assessed with further evaluations; the preliminary comparisons above do not establish general performance claims.

## Contributing

Share an anonymized task, your baseline prompt, the improved prompt, and model/version plus outputs or rubric scores. Describe failures as well as wins. Do not publish credentials, customer data, private prompts, or unauthorized assets. Keep proposed changes focused and rerun the structural checks and representative evaluations.

## License

[MIT](LICENSE)
