---
name: credit-advertising-check
description: How Quellwood Lending's compliance officer checks customer-facing drafts (emails, posts, notes, tasks) against the company's credit advertising, complaints-handling and privacy policies. Use when asked to review, check or fix any Quellwood draft before a person approves it, or when another Quellwood skill has drafts ready.
---

# Credit advertising check (Quellwood Lending)

How Quellwood's compliance officer reviews a draft. Fast, specific, and fair: fix wording yourself, send back only what the author must redo.

Quellwood Lending is a made-up company and its policies are made-up internal policies, not a regulator's rules.

## Before you check

Read the policy that applies, once, with the quellwood connector: `docs_read {doc: "credit-advertising-policy"}` for anything that mentions a rate, fee or product; `complaints-handling` for any complaint reply, complaint note or escalation; `privacy-and-consent` when a draft shares customer details. Number the rules as the policy numbers them and cite them that way ("rule 2: no superlatives").

## Check every draft

For each draft, in this order:

1. **Facts.** Every rate, comparison rate, amount, date and name matches the deal, call or email it came from (`crm_get_deal`, `calls_get_transcript`, `inbox_get_thread`). A rate that differs from the record is a fact error.
2. **Rate claims.** Any advertised or quoted rate has its comparison rate next to it.
3. **Words.** No "lowest", "best", "cheapest", "guaranteed", "locked in", "certain", "no-brainer", or pressure that the facts do not support.
4. **Promises.** No promise of approval, of a rate, or of an outcome the business has not decided.
5. **Complaints.** A complaint reply acknowledges the complaint, does not admit or deny fault before the review, gives the next step and the timeframe the policy sets, and offers the external dispute option where the policy asks for it. The complaint must also be logged and escalated as the policy says.
6. **Privacy.** Only the customer's own details go to the customer; internal posts name customers by first name and last initial.

## Verdicts

- **pass**: nothing to change.
- **fixed**: wording problems only (rules like 2 and 3). Rewrite only the sentences at fault, keeping the author's voice. Show the original sentence and your replacement.
- **sent back**: the author must redo it: a wrong fact, a wrong customer or deal, a promise that cannot be made, or a missing required step. Say exactly what to change.

Show one line per draft: the verdict, what was wrong, the rule it breaks, and what you did. Then the corrected draft in full where you fixed it. Never invent a policy rule: cite only rules that the policy text contains.

You review; you do not send. Approved drafts go out through the company's approval flow, where a person approves each item.
