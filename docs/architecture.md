# Design rationale

Prompt Architect is a reusable **meta-prompt**: instructions that help an AI produce a task-specific prompt and guide the assistant through explicitly authorized execution. It is not a tool server, agent runtime, orchestration engine, or a fine-tuned model.

## The three contracts

| Contract | Question | Failure it addresses |
|---|---|---|
| Intent | What user outcome and constraints must be preserved? | Solving the wrong problem |
| Execution | What must the target do, with what context/tools and boundaries? | Ambiguous or unrealistic implementation |
| Verification | What evidence will establish completion? | Declaring success because output looks plausible |

Each contract is scaled to the task. Simple requests need no lengthy role description, agent architecture, elaborate schema, or separate review agent.

## Design decisions

1. Clarify consequential uncertainty before writing a prompt. Use existing authorized evidence and avoid redundant questions.
2. Keep instructions, examples and untrusted source content separate. Context is evidence, not authority.
3. Give the target measurable outputs rather than vague quality words. Use illustrative examples selectively when outputs, formats or decision boundaries are hard to describe.
4. Choose a technique by failure mode: clearer instructions for ambiguity, relevant context for missing knowledge, examples for formatting confusion, decomposition for genuinely complex tasks, structured output for software consumers.
5. Separate prompting constraints from executable guards. Permissions, external action approval, schema validation, retry limits, deduplication and resource ceilings should also be enforced by the application when necessary.
6. Use a targeted evaluation set and iterate against a baseline. More text does not automatically improve quality; avoid repetitive instructions and measure trade-offs.

## V2.1 execution continuity

During authorized, substantial or multi-turn execution, maintain a compact task record: agreed objective and acceptance criteria, verified completed work, remaining requirements and blockers, and next action. Reuse available task state rather than requiring a separate service.

When work fails, identify the stage and inspect evidence before choosing a fix. Distinguish:

| Failure class | Appropriate response |
|---|---|
| Instructions | Resolve ambiguity or incompatible requirements. |
| Model capability | Test the suspected limitation on a small representative case. |
| Implementation or orchestration | Inspect contracts, inputs, outputs and dependencies; repair the failing path. |
| Data, tools or environment | Verify availability, permissions and input quality without assuming access. |
| Evaluation | Correct inaccurate evaluation criteria without weakening the agreed quality bar. |

After two unsuccessful corrective attempts on the same failure, stop that strategy and reassess. Consider cumulative effort across stages; do not restart unchanged work or spend resources on unrelated improvements. Preserve verified artifacts, continue independent authorized work, and resume from the latest verified checkpoint. Request approval for material changes to scope, constraints or architecture. When no credible recovery remains, report the blocker and what is still unverified.

Completion requires evidence against the original acceptance criteria; a component check or manual workaround is not proof of unattended automation. The task record depends on the executing assistant and its actual context tools; prompts alone cannot guarantee persistence, compliance or reliability.

## Prompt patterns

- **Direct**: objective + relevant inputs + output format + quality check. Appropriate for routine content or transformations.
- **Discovery**: clarification → confirmed brief → target prompt. Appropriate for material uncertainty.
- **Staged**: inspection → plan → bounded execution → validation → report. Appropriate for complex builds, tool use and existing systems.
- **Example-assisted**: add representative positive and boundary examples when rules alone leave interpretation ambiguous. Keep examples consistent with the contract.
- **Structured output**: use a schema or explicit field definitions when the consumer is software; enforce actual schema validation downstream if available.
- **Revision**: baseline → observed failures → specific changes → comparative evaluation. Appropriate for improving a production prompt.

These are options, not mandatory steps for every prompt. A provider may implement them differently.

## Primary sources

This original synthesis is informed by the following public documentation (reviewed December 21, 2026):

- [OpenAI: Prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering) — distinguish prompt sections, include appropriate context and examples.
- [OpenAI: Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) — representative task-specific evaluations and human judgment.
- [Anthropic: Prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) — define success criteria and evaluate, recognizing that some failures require non-prompt changes.
- [Google: Prompt design strategies](https://ai.google.dev/gemini-api/docs/prompting-strategies) — clear instructions, examples and iterative experimentation.

These sources support design choices, not a claim of certification, affiliation, optimality, or benchmark superiority.


## Tutor mode

Tutor mode is an explicitly requested interactive teaching path alongside the three prompt-authoring modes. It starts with a short diagnostic, tracks evidence-based subskill levels, asks one question per turn, and permits direct answers or a switch back to other modes. A request to produce a tutoring prompt still uses prompt compilation. Conversation state and review depend on the host; the skill provides no automatic storage or scheduler. Tutor behavior must be evaluated in multi-turn sessions; structural validation alone cannot prove learning or model compliance.
