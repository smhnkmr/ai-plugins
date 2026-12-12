---
name: lead-follow-up
description: How Quellwood Lending's best broker follows up a lead that went quiet after a rate quote. Use when asked to follow up quoted mortgage or car-loan deals, draft follow-up emails or CRM changes, or summarise the sales pipeline. Uses the quellwood connector; drafts only, a person approves before anything is sent.
---

# Lead follow-up (Quellwood Lending)

How Quellwood's best broker works a quiet lead. Short, personal, useful; never pushy.

Quellwood Lending is a made-up company and all its data is sample data.

## Find the right leads

1. `crm_search_deals` with `quoted_within_days: 7` and `no_reply_since_quote: true`. That list is the work; do not add deals that are not on it.
2. `crm_get_deal` for each one: the quote (rate, comparison rate, sent date), the owner, notes, the last activity.
3. Read `docs_read {doc: "follow-up-playbook"}` once. The playbook beats this skill where they differ.

## Write each email

- From the deal's owner, to the customer's address on the deal. Subject names the product ("Your car loan quote").
- 70 to 110 words. First line: the customer's name and the quote you sent (date, product, amount).
- Restate the quoted rate exactly as the deal shows it, with its comparison rate in the same sentence ("6.49% p.a., comparison rate 6.92% p.a."). No rate without its comparison rate.
- One helpful reason to reply (a question about their timing, a document still needed, the quote's expiry date if the deal shows one).
- One clear next step: reply, or book a 10-minute call.
- Never: "lowest", "best", "cheapest", "guaranteed", "locked in", "won't last", pressure or urgency the deal does not show. Never promise approval or a rate.

## CRM changes

Propose a CRM change only when the deal or the playbook calls for one (the owner is away, the stage is wrong, the playbook says to move or reassign it). Do not propose a routine next-step change for every deal. At most one per deal, listing only the fields that change.

## Check, then show the drafts

If the compliance skill (`credit-advertising-check`) is available, run every email through it before showing it.

Show the person, in this order: one line per deal (customer, product, quoted when, why it is quiet, anything odd); then each email in full (to, subject, body); then each proposed CRM change (deal, field, from, to). The person in this session reviews and edits them.

Do not call `outbox_send_email` or `crm_update_deal` yourself. Sending or changing anything in the company's systems goes through the company's approval flow, where a person approves each item; without that approval the connector refuses the call. Say so in one line at the end.
