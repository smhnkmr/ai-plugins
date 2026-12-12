# quellwood-call-centre

The call-centre lead's method for a complaint: finds the email, the recorded call and the deal, quotes what was actually said, then drafts the reply, the CRM note and the escalation task the complaints policy asks for.

Part of the [Quellwood Lending company plugins](..). Quellwood Lending is a made-up broker; every customer, deal and call is sample data.

## What is in it

- Skill `call-review` (`skills/call-review/SKILL.md`): how the team does the job.
- Connector `quellwood` (`.mcp.json`): the company's sample-data MCP server at `https://quellwood-mcp.vercel.app/api/mcp`. Read tools work; write tools refuse without a person's approval.

## Install

```
/plugin install quellwood-call-centre --marketplace smhnkmr/ai-plugins
```

## Try

```
A customer says we promised a rate we didn't honour. What did the broker actually say?
```

Claude drafts and shows everything for you to review. Nothing is sent or changed: in the company's system that happens only after a person approves each item.
