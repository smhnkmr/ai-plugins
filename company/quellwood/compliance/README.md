# quellwood-compliance

The compliance officer's check for any customer-facing draft: facts against the record, comparison rates, banned words, promises, complaint steps and privacy, citing the company's own policy rules. Fixes wording itself; sends back what the author must redo.

Part of the [Quellwood Lending company plugins](..). Quellwood Lending is a made-up broker; every customer, deal and call is sample data.

## What is in it

- Skill `credit-advertising-check` (`skills/credit-advertising-check/SKILL.md`): how the team does the job.
- Connector `quellwood` (`.mcp.json`): the company's sample-data MCP server at `https://quellwood-mcp.vercel.app/api/mcp`. Read tools work; write tools refuse without a person's approval.

## Install

```
/plugin install quellwood-compliance --marketplace smhnkmr/ai-plugins
```

## Try

```
Check this draft email against our credit advertising policy: <paste the draft>
```

Claude drafts and shows everything for you to review. Nothing is sent or changed: in the company's system that happens only after a person approves each item.
