# quellwood-chief-of-staff

The chief of staff: classifies a request, plans it, uses the team skills and the company connector, checks the drafts, and presents every action in one list for a person to approve. Works best with the four team plugins installed.

Part of the [Quellwood Lending company plugins](..). Quellwood Lending is a made-up broker; every customer, deal and call is sample data.

## What is in it

- Skill `chief-of-staff` (`skills/chief-of-staff/SKILL.md`): how the team does the job.
- Connector `quellwood` (`.mcp.json`): the company's sample-data MCP server at `https://quellwood-mcp.vercel.app/api/mcp`. Read tools work; write tools refuse without a person's approval.

## Install

```
/plugin install quellwood-chief-of-staff --marketplace smhnkmr/ai-plugins
```

## Try

```
A customer says we promised a rate we didn't honour. Sort it out.
```

Claude drafts and shows everything for you to review. Nothing is sent or changed: in the company's system that happens only after a person approves each item.
