# Decision rules

The user's first four screenshot checks are DO intent, steady demand, weak top 10, and AI Overview can't complete the task. Checks 5–9 are additional agreed workflow checks. The screenshot's fifth original item was not visible; do not claim to know it.

Statuses:
- PASS: sufficient relevant evidence meets the stated threshold.
- FAIL: evidence contradicts a criterion.
- PARTIAL: some evidence, but meaningful gaps remain.
- UNVERIFIED: missing, inaccessible or stale evidence, or check not performed.

Verdict (all nine required):
- BUILD: nine PASS; no unverified essential facts.
- REJECT: one or more FAIL for the candidate as scoped. A different keyword or revised tool must be treated as a new candidate and revalidated.
- INVESTIGATE: no FAIL but at least one PARTIAL or UNVERIFIED.

Never use a weighted total to override a failed check. Do not recommend "build first" if verdict is INVESTIGATE. It is acceptable to say which candidate to research first. If no BUILD candidate exists, state "No fully validated opportunity found."

Thresholds in the research protocol are default screening heuristics, not SEO laws or guarantees. Declare any user-authorized change and why; never move a threshold simply to pass a favored candidate. Report source limitations, unverified metrics, data conflicts and assumptions. A cheaper MVP is not evidence of rankability. A high-volume keyword is not traffic or profit. Avoid traffic forecasts unless explicitly modeled as scenarios with assumptions.

Optional machine-readable assessment schema:

```json
{
  "candidate": "Example tool",
  "market": "US",
  "checks": [
    {"id": 1, "status": "PASS", "evidence": ["Source/date and concrete finding"]},
    {"id": 2, "status": "UNVERIFIED", "evidence": ["Reason missing"]}
  ],
  "verdict": "INVESTIGATE"
}
```

Include all IDs 1–9 exactly once. Each check needs evidence or an explanation of missing evidence. The example is abbreviated. The validator rejects missing/duplicate IDs, empty evidence, invalid statuses and inconsistent verdicts. It cannot verify factual truth or source quality.
