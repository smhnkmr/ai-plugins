# quellwood-sales

The sales team's method for leads that went quiet after a rate quote: finds them in the CRM, drafts a short personal follow-up per deal with the rate and its comparison rate, and proposes a CRM change only where the playbook calls for one.

Part of the [Quellwood Lending company plugins](..). Quellwood Lending is a made-up broker; every customer, deal and call is sample data.

## What is in it

- Skill `lead-follow-up` (`skills/lead-follow-up/SKILL.md`): how the team does the job.
- Connector `quellwood` (`.mcp.json`): the company's sample-data MCP server at `https://quellwood-mcp.vercel.app/api/mcp`. Read tools work; write tools refuse without a person's approval.

## Install

```
/plugin install quellwood-sales --marketplace smhnkmr/ai-plugins
```

## Try

```
Follow up every lead that went quiet after a rate quote this week.
```

Claude drafts and shows everything for you to review. Nothing is sent or changed: in the company's system that happens only after a person approves each item.
