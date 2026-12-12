---
name: daily-reporting
description: How Quellwood Lending's operations analyst writes the morning briefing for #ops-desk from the pipeline, follow-up and call-centre reports. Use for a Quellwood daily briefing, pipeline or conversion questions, and any numbers summary. Uses the quellwood connector; the briefing is a draft a person approves before it is posted.
---

# Daily reporting (Quellwood Lending)

How Quellwood's operations analyst writes the 8:00 briefing. Numbers first, then what needs a person today.

Quellwood Lending is a made-up company and all its data is sample data.

## Gather

1. `reports_get {report: "pipeline_summary"}` and `reports_get {report: "follow_ups_due"}`.
2. `reports_get {report: "call_centre_daily"}`.
3. Only if something is missing: `crm_search_deals {stuck_days: 14}`.

If sales or call-centre findings are already in this conversation, use them; do not re-fetch what they already report.

For a single question ("What was our conversion last month?"), answer it from the report that holds it (`conversion_monthly`, with `month` if asked) in one or two sentences, and stop.

## Write the post

A chat post for `#ops-desk`, at most 160 words, plain text, this shape:

```
Good morning team. Briefing for <weekday date>.
Pipeline: <n> open deals, $<total> (<change vs last report, if the report gives it>).
Settling this week: <n> (<first names + last initial>).
Follow-ups due today: <n>; overdue: <n> (<owner>: <n>).
Stuck deals (14+ days): <n>: <short list>.
Call centre: <calls>, <answer rate>, <complaints open>.
Needs a person today: <1 to 3 bullets>.
```

- Every number comes from a report or a team finding, unchanged. If a number is missing, leave the line out; never estimate.
- Customers by first name and last initial only. No rates in the briefing.
- "Needs a person today" is the useful part: name the owner and the action.

## Show the person

The three numbers that matter most today, one line each; then the post in full, with its channel. If the compliance skill (`credit-advertising-check`) is available, check the post with it first.

Do not call `chat_post_message` yourself. Posting goes through the company's approval flow, where a person approves it; without that approval the connector refuses the call. Say so in one line at the end.
