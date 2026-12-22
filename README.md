# Prompt Architect

**Turn a rough idea into a clear, executable, testable prompt.**

Prompt Architect is a model-agnostic requirements-to-prompt workflow. It interviews you only when needed, understands existing work, resolves ambiguity and produces a prompt you can hand to an AI assistant. It does not assume that longer prompts, extra agents, or more tools make a result better.

## Quick start (no dependencies)

1. Open [SKILL.md](SKILL.md).
2. Copy the instructions starting with the `# Prompt Architect` heading into a new chat; append your request.
3. Answer relevant discovery questions, or ask for **Quick mode**.
4. Copy the resulting prompt into the assistant that will execute it.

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
    H --> I[Execute separately and evaluate actual results]
    I --> J[Refine against baseline]
```

The workflow explicitly separates **prompt creation**, **project execution**, and **evidence of success**.

| Mode | When to use |
|---|---|
| Discover | You have a new idea or vague requirements. |
| Quick | You have a sufficient brief or need an immediate conditional prompt. |
| Audit | You want to diagnose and improve an existing prompt. |

## What's included

- [SKILL.md](SKILL.md) — single source of truth; portable meta-prompt and optional agent skill.
- [Architecture](docs/architecture.md) — design rationale, guardrails, prompt patterns, and primary-source references.
- [Educational video example](examples/educational-video.md) — discovery through a complete execution prompt.
- [Existing software example](examples/software-improvement.md) — preservation, testing, and a concrete handoff.
- [Evaluation guide](evals/README.md) and [cases](evals/cases.json) — repeatable rubric and benchmark protocol.
- [Validation script](scripts/check_repo.py) — local structural integrity checks with no third-party dependencies.
- [Unit tests](tests/test_check_repo.py) — check the local validation utilities.

## Benchmark Results

| Benchmark | Task | Baseline | Prompt Architect | Change |
|---|---|---:|---:|---:|
| [001](evals/results/benchmark-001/results.md) | Content generation | 85 | 85 | 0 |
| [002](evals/results/benchmark-002/results.md) | Engineering planning | 78 | 84 | +6 |
| [003](evals/results/benchmark-003/results.md) | Product design and discovery | 80 | 85 | +5 |

All scores are out of 100 under task-specific rubrics. Each benchmark includes collected output evidence (chat exports or manually collected transcripts), evaluation details, limitations, and SHA-256 integrity checksums.

These are preliminary, manually scored, unblinded single-task comparisons. Exact model/settings and other controls were not fully verified; results do not establish generalized superiority, native skill compatibility, or production readiness. The third benchmark also records a lower requirements-discovery subscore despite its higher overall score.

## Validate locally

With Python 3.10+:

```sh
python scripts/check_repo.py
python -m unittest discover -s tests -v
```

No network requests are made by these commands. Structural tests do not establish model quality. Follow the evaluation guide to compare plain requests against Prompt Architect-generated prompts on the same target model. Record model, version, outputs, ratings, and constraints. Report regressions and costs, not just averages.

## Quality commitments

- Ask fewer, better questions; never make up missing context.
- Use examples and structured formats when they actually help.
- Preserve hard requirements and separate assumptions.
- Define observable acceptance criteria and evidence.
- Keep security enforcement in tools/application layers, not only in prompts.
- Prefer adaptation and measured improvement over universal prompt formulas.

This is an evidence-informed framework, not a certified standard. No prompt guarantees factual accuracy, tool access, safe autonomy or perfect instruction following. Cross-model effectiveness must be assessed with further evaluations; the preliminary comparisons above do not establish general performance claims.

## Contributing

Share an anonymized task, your baseline prompt, the improved prompt, and model/version plus outputs or rubric scores. Describe failures as well as wins. Do not publish credentials, customer data, private prompts, or unauthorized assets. Keep proposed changes focused and rerun the structural checks and representative evaluations.

## License

[MIT](LICENSE)
