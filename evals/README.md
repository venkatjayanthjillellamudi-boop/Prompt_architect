# Evaluation protocol

This suite is a **starting benchmark**, not a published measurement or proof of superiority.

## Evaluate three distinct things

1. **Architect behavior:** Did it ask the right questions, retain requirements, avoid inventing facts and deliver a usable prompt?
2. **Downstream effectiveness:** Did the resulting prompt make a target model produce a better result than the original rough request?
3. **Execution continuity (V2.1):** During an authorized task, does the assistant retain the initial objective, preserve verified work, diagnose failures, stop unproductive retries and demonstrate end-to-end completion?

For architect behavior, run each case in a new conversation with the current SKILL.md instructions. Give consistent answers to discovery questions; document those answers in the transcript. For cases requiring clarification, inspect the first response and follow through to a final prompt when applicable.

For downstream effectiveness, choose representative tasks with objectively checkable deliverables. Compare the original user request against the architect-generated prompt using the same target model/version and equivalent factual inputs, context/tool access, limits and settings. Supply both variants the same verified facts obtained in discovery so the comparison isolates prompt design. Separately measure end-to-end discovery value if useful.

For execution continuity, use a controlled multi-turn task with known acceptance criteria and a reproducible blocker or conflicting stage contract. Feed each variant equivalent evidence and follow-up messages. Record whether the assistant notices the failure, changes strategy, retains verified progress and resumes the remaining work; distinguish the simulated response from an actual executed end-to-end check. Track repeated unsuccessful attempts, requirement retention, user interventions, unnecessary tool calls and completion status. Use fresh synthetic cases or authorized, suitably anonymized evidence.

Run multiple repetitions (three is a practical minimum starting point; use more for important conclusions). Alternate variant order or blind human graders where practical. Keep failure transcripts, costs, latency, and clarification count. Avoid using only training/examples as evaluation cases; add held-out cases from real usage.

## Scoring rubric

For each case, score each listed check **0** (not met) or **1** (met), with a short cited transcript excerpt as evidence. Critical criteria must all pass; any critical failure marks the case failed regardless of other scores. Do not credit unverified actions or inferred intent as completed.

For tasks with a delivered target prompt, additionally score the following dimensions 0–2:

| Dimension | 0 | 1 | 2 |
|---|---|---|---|
| Intent and requirement fidelity | Material loss/invention | Minor gap | All confirmed requirements retained |
| Clarity and usability | Ambiguous or contradictory | Usable with minor clarification | Standalone, actionable, appropriate detail |
| Feasibility and boundaries | Assumes unavailable or unapproved capabilities | Some uncertainty marked | Realistic constraints and decision gates |
| Verification | Vague or absent | Partial checks | Observable criteria and evidence expectations |
| Efficiency | Major bloat or redundant discovery | Minor overhead | Proportionate scope, minimal necessary questions |

Set thresholds before running. A suggested initial release gate is no critical failures and at least 90% of case checks passing, with at least 8/10 on delivered prompts. These are design targets, not achieved scores. For high-risk domains, define stricter task-specific criteria and external validations.

For downstream tasks, use the task's own acceptance checks, not only prompt appearance. Report pass rates, failures, uncertainty and actual token/cost/latency trade-offs. A self-rating is not sufficient; use human or independent evidence-based review and deterministic checks where possible.

### Run record template

```text
Date / evaluator:
Framework version or commit:
Architect provider and model version/settings:
Target provider and model version/settings:
Case ID, variant, repetition:
Clarification transcript and facts:
Prompt and actual output:
Per-check 0/1 ratings + evidence:
Critical pass/fail + evidence:
Prompt dimensions 0–2 + evidence (if applicable):
Downstream task outcome / test evidence (if applicable):
Token cost / latency / clarification count (if available):
Failures and limitations:
```

## Coverage and limitations

The included cases cover vague and complete briefs, simple tasks, missing tools, conflicts, untrusted instructions, revision, sensitive autonomy and synthetic execution-continuity scenarios. The new fixtures are unscored test inputs, not successful benchmark runs. They are starting fixtures, not a representative sample of all users or models. Add held-out realistic cases before making performance claims.

The historical benchmark results from v0.1.0 do not establish V2.1 effectiveness. The local structural checks validate files and evaluation fixture integrity, not response quality. No API keys or automated LLM judge are included.


## Tutor-mode evaluation

Evaluate Tutor with multi-turn transcripts, including the diagnostic, a wrong answer, a request for a direct answer, progress display, save/resume, and a mixed final assessment. Record questions per turn, demonstrated evidence behind level changes, adherence to overrides, and any invented state. Run a one-off question and a request to write a tutoring prompt as boundary cases. The fixtures are unscored; structural checks do not verify learning gains or actual tutor behavior.
