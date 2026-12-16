# Ultimate SEO — SEO & AI Search Intelligence

A tool-agnostic Agent Skill for modern SEO and generative AI discovery. Use this with a coding assistant, research agent or marketing workflow: it teaches the agent how to work with the SEO tools and authorized data it already has, not how to pretend it has them.

## What it does

- Keyword insights: search demand, traffic potential, intent, ranking feasibility, competitors and URL mapping.
- Technical audit: crawling, rendering, indexing, redirects, schema, speed, accessibility and analytics diagnosis.
- Content and distribution: search-led briefs, original evidence, internal links, digital PR and legitimate mentions.
- AEO/GEO: prompt libraries, repeatable AI visibility tests, citations, brand accuracy, platform controls and measurement.
- Business outcomes: evidence-first prioritization, qualified leads/pipeline and validation plans.

Compiled from three full-length SEO/AI search course and practitioner transcripts, with current primary documentation checked December 16, 2026. The skill contains original synthesized procedures and source links; no copyrighted transcripts. It is not a guarantee of rankings, citations or revenue.

## Install

The canonical package is [`skills/seo-ai-search-intelligence/`](skills/seo-ai-search-intelligence/SKILL.md), compliant with the [Agent Skills directory format](https://agentskills.io/specification). Copy the **whole folder**, including references.

### Codex (one repository)
From your project directory, clone the source somewhere outside your project, then copy the folder:
```bash
git clone https://github.com/JEDIx420/ultimateseo.git /tmp/ultimateseo
mkdir -p .agents/skills
cp -R /tmp/ultimateseo/skills/seo-ai-search-intelligence .agents/skills/
```

For all projects on your machine, copy into `~/.agents/skills/` instead. For Claude Code, use `.claude/skills/` for a project or `~/.claude/skills/` for your user. Start a new agent session if needed. See your agent's skill discovery documentation for other clients.

### Any other AI agent
Provide the canonical folder as attachments/workspace context, or generate a self-contained Markdown file (no auxiliary references needed):
```bash
python3 scripts/build_standalone.py > SKILL.md
```
Run the command from the cloned repository, then pass the generated file to your agent. Do not overwrite an existing project skill.

### Example prompts
- “Use seo-ai-search-intelligence to audit my website. Start with actual data and prioritize the ten highest-impact fixes.”
- “Research the keywords our customers actually use. Distinguish search volume and traffic potential; map each cluster to a page.”
- “Audit my brand in ChatGPT and Google AI search, separating brand mentions, recommendations, citations and factual accuracy.”
- “Build a founder-led video/content roadmap for my B2B products using observed search intent, differentiated proof and qualified lead goals.”

The skill requires no particular SEO subscription, executable or API key. Live analysis requires appropriate tools/authorized data; it works in a reduced evidence mode when they are absent. No tool credentials are stored in this repo. Configure your own tools through your agent's normal mechanisms.

## Project structure

```text
skills/seo-ai-search-intelligence/
  SKILL.md
  references/
    seo-research-content.md
    technical-analytics.md
    ai-search.md
    measurement-delivery.md
    sources.md
examples/
  evaluation-cases.md
scripts/
  build_standalone.py
  validate_skill.py
```

The small skill entry point routes to references only as needed; a one-file export is available for chat-only agents. The sources reference includes the three original videos and official docs. Update date-sensitive product, crawler and report details against primary sources before relying on them.

## Validate locally

```bash
python3 scripts/validate_skill.py
python3 scripts/build_standalone.py > /tmp/ultimate-seo-standalone.md
```

The validator checks frontmatter, naming, reference integrity, body limits and curriculum coverage. [Evaluation cases](examples/evaluation-cases.md) provide manual behavioral checks in any AI agent. These tests do not claim to benchmark live search accuracy: actual tool coverage, model behavior, website data and user authorization vary.

## Contributing

Use evidence and reproducible examples. Distinguish primary measurements from vendor estimates; include dates and source URLs for mutable claims. Keep provider-neutral instructions in the core and detailed methods in focused references. Do not commit private customer data or credentials. Validate changes locally before contributing.

## License

[MIT](LICENSE). Use, adapt, and distribute this skill in personal or commercial projects while retaining the copyright and license notice. Linked third-party resources remain subject to their respective rights.
