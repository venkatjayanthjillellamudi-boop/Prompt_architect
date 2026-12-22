# Example: Educational video generator

Illustrative exchange. These details are fictional and not claims about a real project.

**User:** I want an agent that makes educational videos.

**Architect:** Who is the audience, and what should they understand after watching?

**User:** Beginners learning AI engineering, one technical concept per video.

**Architect:** What does your output look like? A script, storyboard, or fully rendered video, and what duration/language?

**User:** A rendered 60–90-second English video with narration, original visuals and subtitles.

**Architect:** What do you already have?

**User:** A Python script that accepts narration and produces audio. No video generator. Local rendering is preferred, and no paid services without approval.

**Architect:** Do you want it to automatically publish videos or only produce a reviewable file?

**User:** Produce a reviewable MP4. Verify technical accuracy before rendering; no automatic publishing.

## Compiled prompt

```text
Help me build a reviewable educational video generator for beginner AI engineering learners. A successful video teaches one concept, not merely lists definitions.

Confirmed inputs and requirements:
- 60–90-second English MP4 with narration, original explanatory visuals and subtitles.
- Existing Python narration-to-audio script; inspect it before deciding how to integrate it.
- Prefer local rendering; obtain approval before adding any paid service.
- No publishing or external distribution.
- Technical accuracy must be checked before expensive rendering.

Start by inspecting the existing script and environment. Preserve the working audio path. Propose the simplest end-to-end workflow and identify any missing inputs or incompatible dependencies before changing files. Ask only for choices that materially affect the outcome.

Implement in small stages: topic and reliable research, time-aware script, factual/teaching review, narration, storyboard matched to actual audio timing, original visuals and captions, render, then final verification. Use deterministic code for timing, files, and rendering. Use a model only where language, research synthesis, or visual planning benefits from it. Do not introduce separate agents if simple stages suffice. Keep source references and distinguish hypothetical illustrations from real data. Bound revision attempts and surface unresolved issues for review instead of looping indefinitely.

Acceptance criteria:
- One rendered MP4 opens and plays; duration is measured at 60–90 seconds.
- Narration, visuals and captions convey the same concept and are aligned at scene transitions.
- Material factual claims are supported by sources; unresolved claims are not silently accepted.
- The existing audio script remains functional; record its baseline and regression-test it.
- No unapproved paid services or external publishing; document actual render and verification commands.
- If a required tool or source is inaccessible, disclose the blocker and what remains unverified.

Return the project files, run instructions, actual test/render evidence, important decisions, remaining limitations, and the verified output path. Do not claim full completion until the artifact and criteria are checked.
```

This prompt is illustrative; real execution may require clarification about the topic, device, accessibility, or licensed assets.
