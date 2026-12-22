# Example: Improve existing software without breaking it

**User:** Give me a prompt for improving my Python 3.12 sales reporter. CSV input and PDF output already work. Add totals per store, preserve the existing layout, use no new libraries or network, and keep the task within two hours. Existing unittest tests must still pass. Don't implement now.

**Architect:** No extra discovery is needed; where totals belong is a decision the target assistant can resolve by inspecting the current report. Here is the prompt.

```text
Improve my existing Python 3.12 sales reporter to add accurate totals per store without breaking current CSV input, PDF output, or report layout.

Limit the work to two hours, including validation. Use the project's existing libraries and standard library only; no new dependencies, network or database. Do not refactor unrelated components.

Inspect the script, sample CSV/PDF, and unittest suite. Run the existing tests and capture the baseline. Identify the store field, sales measures, numeric precision, and layout conventions. If the intended totals or placement cannot be inferred from the current project, ask before making a consequential change.

Implement the smallest maintainable addition. Reuse existing parsing, formatting and arithmetic conventions. Preserve existing totals, behavior and report layout except for the agreed addition.

Acceptance criteria:
- All existing tests pass; add tests for multiple stores, repeated store rows, single-store data and relevant empty or invalid inputs.
- Store totals reconcile to the same measure in the overall total.
- Generated sample PDF is readable and existing content and layout remain intact except for the new totals.
- Python 3.12 compatibility, existing input format and dependency restrictions are preserved.

Run the full suite and compare a generated sample report to baseline. Report the commands, outputs, files modified, decisions, and any evidence you could not collect. Stop at the time limit and disclose incomplete work rather than claiming success.
```
