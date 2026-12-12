---
name: call-review
description: How Quellwood Lending's call-centre lead reviews recorded calls and customer complaints, and drafts the reply, the CRM note and the escalation. Use for a Quellwood complaint, a disputed promise or rate, or a summary of call-centre activity. Uses the quellwood connector; drafts only, a person approves before anything is sent.
---

# Call review (Quellwood Lending)

How Quellwood's call-centre lead handles a complaint about something said on a call. Establish what was said before anyone replies.

Quellwood Lending is a made-up company and all its data is sample data.

## Establish the facts

1. Find the complaint: `inbox_list_threads` (`query` with the topic, e.g. "rate", or `unanswered_only: true`), then `inbox_get_thread`. Note the customer, what they say was promised, and what they ask for.
2. Find the call: `calls_search {customer}`, then `calls_get_transcript`. Quote the exact words the broker used (who, when). Note whether they are a promise ("will", "locked in") or a hedge ("should", "expect").
3. Check the deal: `crm_get_deal`: the rate quoted, the rate the lender approved, any rate-lock record.
4. Read `docs_read {doc: "complaints-handling"}` once for the steps and timeframes.

## Drafts (one each, unless the request asks otherwise)

- **Reply email** to the customer, 90 to 140 words: thank them and acknowledge the complaint in their words; say plainly what the record shows (no blame, no admission of fault before the review); the next step and the timeframe from the policy; who will contact them; how to escalate externally if the policy says so. No rate without its comparison rate.
- **CRM note** on the deal, 40 to 80 words: what the customer says, what the call shows (with the quote and call date), what was sent, what happens next.
- **Escalation task**: to the person the complaints policy names (or the broker's manager), due within the policy's timeframe; three lines of facts.

If the compliance skill (`credit-advertising-check`) is available, run every draft through it before showing it.

## Show the person

First the facts: the call quote, the gap between what was said and what happened, and the policy step that applies. Facts from the tools only. Then each draft in full, in this order: the reply email, the CRM note, the escalation task.

Do not call `outbox_send_email`, `crm_add_note` or `tasks_create` yourself. Sending or recording anything in the company's systems goes through the company's approval flow, where a person approves each item; without that approval the connector refuses the call. Say so in one line at the end.

For a daily summary: `reports_get {report: "call_centre_daily"}`: calls, answer rate, complaints open, anything overdue. Three lines.
