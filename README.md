# ai-plugins

Claude Code plugins, mods and skills. This repository is also a plugin marketplace: add it once, then install any plugin here by name.

## Install a plugin

At the prompt of a terminal session:

```
/plugin install local-router --marketplace smhnkmr/ai-plugins
```

From a shell:

```
claude plugin install local-router --marketplace smhnkmr/ai-plugins
```

Answer `y` to add the marketplace, then pick a scope. In the Desktop app, where `/plugin` does not run, click + next to the prompt box, then Plugins, Add marketplace with `smhnkmr/ai-plugins`, then Add plugin.

## Plugins

| Name | What it does |
| --- | --- |
| [local-router](mods/local-router) | Picks each subagent's model by task complexity, on your machine. Heavy work to Opus, light checks to Sonnet, read-only research to Haiku. Records what each subagent cost. No network. |
| [orchestrator](mods/orchestrator) | Makes the main model an orchestrator: four named cheap agents (scout, researcher, worker, verifier) and a system-prompt section with the economics of delegation. A switch in `/config`. No network. |
| [vimeo-feedback](plugins/vimeo-feedback) | A skill. Give it a Vimeo link to a tester's screen recording and get a timestamped list of what they reported, with transcript and frames. Vimeo blocks plain fetching; this goes through the embed player. Network, obviously. |

The router and the orchestrator are independent and work together: the router respects the orchestrator's pinned agent models and routes the main model's generic spawns.

## Company plugins

A company marketplace gives each team one plugin: the team's Skill (how its best person does the job) plus the company's connector into its systems, managed centrally and pushed to staff with managed settings. These five are for Quellwood Lending, a made-up mortgage and car-loan broker; all its data is sample data, and its connector refuses to send or change anything without a person's approval. See [company/quellwood](company/quellwood).

| Name | Skill | What it does |
| --- | --- | --- |
| [quellwood-chief-of-staff](company/quellwood/chief-of-staff) | `chief-of-staff` | Classifies a request, plans it, uses the team skills, checks the drafts, and presents every action for approval. |
| [quellwood-sales](company/quellwood/sales) | `lead-follow-up` | Follows up leads that went quiet after a rate quote: one short email per deal, rate with its comparison rate. |
| [quellwood-compliance](company/quellwood/compliance) | `credit-advertising-check` | Checks customer-facing drafts against the credit advertising, complaints and privacy policies; fixes the wording. |
| [quellwood-call-centre](company/quellwood/call-centre) | `call-review` | Establishes what was said on a call before a complaint is answered; drafts the reply, CRM note and escalation. |
| [quellwood-finance-ops](company/quellwood/finance-ops) | `daily-reporting` | Writes the morning briefing and answers numbers questions, every number from a report. |

## Develop

Load a mod from the clone for one session:

```
claude --plugin-dir ./mods/local-router
```

Check and test it:

```
claude plugin validate ./mods/local-router
claude plugin test ./mods/local-router
```

An interactive session watches a `--plugin-dir` folder and reloads the mod when a file is saved.

## License

MIT. See [LICENSE](LICENSE).
