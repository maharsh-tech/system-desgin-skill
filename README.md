# System Design Skills for Real Projects

**12 portable, source-linked Agent Skills** for real projects: 11 focused system-design workflows and a project-intake skill that asks the right questions before building. They guide an AI coding assistant through the existing code, consequential product decisions, a small implementation, failure cases and evidence-based verification. They don't require an API key, runtime service or copied textbook.

## Install

### Claude Code plugin (all 12 skills)

In Claude Code, run:

```text
/plugin marketplace add maharsh-tech/system-desgin-skill
/plugin install system-design-skills@maharsh-system-design
```

The first command registers this repository's [marketplace](.claude-plugin/marketplace.json); the second installs the [plugin](.claude-plugin/plugin.json). Invoke a skill with `/system-design-skills:project-intake` or let Claude select one when relevant. For a one-session local test after cloning, run `claude --plugin-dir .` from this repository and use the same namespaced command. A plugin is distinct from the Claude Code editor/IDE extension; these skills work in Claude Code wherever it runs. [Plugin installation documentation](https://code.claude.com/docs/en/plugins/install.md).

### Individual skills (Claude Code, Cursor, Copilot and other agents)

| AI coding assistant | Project installation |
| --- | --- |
| Claude Code | Copy the desired directories from this repo's `skills/` into your project's `.claude/skills/` |
| Cursor | Copy the desired directories from `skills/` into your project's `.cursor/skills/` |
| VS Code / GitHub Copilot | Copy the desired directories from `skills/` into your project's `.github/skills/` |
| Other agents implementing [Agent Skills](https://agentskills.io/specification) | Copy each desired `skills/<name>/` directory into that agent's documented project-skill location |

Copy the **whole** skill directory containing `SKILL.md`; cloning this repository inside an existing project does not install its skills at the parent project root. Individual Claude Code skills run as `/project-intake`, without the plugin prefix. Do **not** also copy the same skills into your project's `.claude/skills/` if you install the plugin; that would load duplicates. Restart or refresh skill discovery if the editor doesn't find new skills. [Claude Code skill locations](https://code.claude.com/docs/en/skills.md#where-skills-live) · [VS Code Copilot skill locations](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference#_skill-locations) · [Cursor Agent Skills announcement](https://prod.cursor.com/changelog/2-4).

Alternatively, from your project root, the third-party [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) can preview and install individual skills for multiple agents:

```sh
npx skills add maharsh-tech/system-desgin-skill --list
npx skills add maharsh-tech/system-desgin-skill --agent claude-code cursor --skill '*' --yes
```

Review any downloaded skills and third-party installers before running them. Do not use both this CLI and the plugin for the same skill set.

## Pick a skill

| Skill | What it does |
| --- | --- |
| [`project-intake`](skills/project-intake/SKILL.md) | Inspect a project and ask only decisions that change its design |
| [`system-basics`](skills/system-basics/SKILL.md) | Trace client → API → data and trust boundaries |
| [`design-qualities`](skills/design-qualities/SKILL.md) | Make reliability, scalability, maintainability measurable |
| [`failure-modes`](skills/failure-modes/SKILL.md) | Identify and test failures, retries and recovery |
| [`safe-delivery`](skills/safe-delivery/SKILL.md) | Release gradually with compatible migrations and rollback |
| [`scale-on-demand`](skills/scale-on-demand/SKILL.md) | Measure first, then choose capacity, cache, queue or partition |
| [`data-model-choice`](skills/data-model-choice/SKILL.md) | Choose SQL/document modeling from invariants and queries |
| [`transactions-concurrency`](skills/transactions-concurrency/SKILL.md) | Keep concurrent writes and side effects correct |
| [`query-indexes`](skills/query-indexes/SKILL.md) | Measure and add only useful indexes |
| [`storage-engines`](skills/storage-engines/SKILL.md) | Inspect WAL, LSM/B-tree behavior and durability |
| [`specialized-data-stores`](skills/specialized-data-stores/SKILL.md) | Decide when search, time series or analytics needs a new store |
| [`service-boundaries`](skills/service-boundaries/SKILL.md) | Keep a modular monolith or extract a service safely |

**Example prompts** for the plugin (omit the `system-design-skills:` prefix if you installed individual skills):

```text
/system-design-skills:project-intake I have a bootstrap project for a booking app.
Ask only the questions that change its architecture, then build the smallest complete booking flow.

/system-design-skills:transactions-concurrency Two buyers may reserve the last seat.
Inspect my schema and code, fix the race using my existing database, and add a concurrent test.

/system-design-skills:scale-on-demand Catalog queries are slow under load. Measure the
bottleneck before suggesting a cache, queue or additional servers.
```

Each skill is a focused workflow, not a bundled chatbot or an automated guarantee of production readiness. Read and adapt its recommendation to the codebase, execute the proposed checks, and review high-impact changes before deploying.

## Source policy and validation

The [reading guide](docs/source-map.md) maps each skill to primary engineering documentation. [*Designing Data-Intensive Applications*](https://www.oreilly.com/library/view/designing-data-intensive/9781098119058/), [Google SRE](https://sre.google/sre-book/table-of-contents/), [book-to-skill](https://github.com/virgiliojr94/book-to-skill) and the [system-design reading list](https://github.com/ajaydubey777/SystemDesignArchitecture) are **references, not material copied into this repository**. External books, PDFs, archives and projects retain their own copyright and terms.

```sh
python -I -m unittest discover -s tests -v
```

The tests check skill structure, topic coverage, references and common accidentally included files. These checks are not a secret scanner: review staged changes before publishing. They cannot prove an LLM's answer or a real product will be correct. Test your own app and its actual failure cases. Contributions should include a user problem, decision trade-offs, verification/failure case and a primary source. The existing [MIT license](LICENSE) applies to the original files in this repository only.
