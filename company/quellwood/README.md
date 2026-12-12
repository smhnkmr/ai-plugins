# Quellwood Lending: company plugins

Quellwood Lending is a **made-up** mortgage and car-loan broker in Brisbane, Australia, with 14 staff. It does not exist. Every customer, deal, email, call and report here is sample data.

These five plugins show what a company AI marketplace looks like: each team gets one plugin that holds the team's Skill (how its best person does the job) and the company's connector (an MCP server into the CRM, inbox, calls, documents and reports). The company manages them in one place and pushes them to staff with managed settings, so everyone works from the same method and the same systems.

They come from the "Chief of Staff" demo in the showroom at [mkumar.dev](https://mkumar.dev/about), where the same Skills run as agents on Claude Managed Agents.

## The plugins

| Plugin | Skill | For |
| --- | --- | --- |
| [quellwood-chief-of-staff](chief-of-staff) | `chief-of-staff` | Any request: classify, plan, use the team skills, check, present everything for approval, report |
| [quellwood-sales](sales) | `lead-follow-up` | Following up leads that went quiet after a rate quote |
| [quellwood-compliance](compliance) | `credit-advertising-check` | Checking customer-facing drafts against the credit advertising, complaints and privacy policies |
| [quellwood-call-centre](call-centre) | `call-review` | Complaints about what was said on a call; reply, CRM note, escalation |
| [quellwood-finance-ops](finance-ops) | `daily-reporting` | The morning briefing and numbers questions |

Each plugin connects to the same server, named `quellwood`: `https://quellwood-mcp.vercel.app/api/mcp` (streamable HTTP, no sign-in, sample data only).

## Install

```
/plugin install quellwood-chief-of-staff --marketplace smhnkmr/ai-plugins
/plugin install quellwood-sales --marketplace smhnkmr/ai-plugins
/plugin install quellwood-compliance --marketplace smhnkmr/ai-plugins
/plugin install quellwood-call-centre --marketplace smhnkmr/ai-plugins
/plugin install quellwood-finance-ops --marketplace smhnkmr/ai-plugins
```

Install the chief of staff with the four team plugins to get the whole office; any one team plugin also works on its own.

Things to ask:

- "Follow up every lead that went quiet after a rate quote this week."
- "A customer says we promised a rate we didn't honour. Sort it out."
- "What was our lead-to-settlement conversion last month?"
- "Write today's briefing for #ops-desk."

## A person must approve

The connector has nine read tools (deals, inbox, calls, documents, reports) and five write tools (send an email, update a deal, add a note, create a task, post to chat). The write tools refuse every call that does not carry an approval the company's approval flow issues after a person approves the item. From Claude Code they always refuse, and that is the point: the Skills draft everything and show it to you, and nothing reaches a customer or a record until a person says yes.
