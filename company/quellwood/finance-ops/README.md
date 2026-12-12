# quellwood-finance-ops

The operations analyst's morning briefing for #ops-desk: pipeline, settlements, follow-ups due, stuck deals, call centre, and what needs a person today. Every number from a report, unchanged. Also answers numbers questions.

Part of the [Quellwood Lending company plugins](..). Quellwood Lending is a made-up broker; every customer, deal and call is sample data.

## What is in it

- Skill `daily-reporting` (`skills/daily-reporting/SKILL.md`): how the team does the job.
- Connector `quellwood` (`.mcp.json`): the company's sample-data MCP server at `https://quellwood-mcp.vercel.app/api/mcp`. Read tools work; write tools refuse without a person's approval.

## Install

```
/plugin install quellwood-finance-ops --marketplace smhnkmr/ai-plugins
```

## Try

```
Write today's briefing for #ops-desk.
```

Claude drafts and shows everything for you to review. Nothing is sent or changed: in the company's system that happens only after a person approves each item.
