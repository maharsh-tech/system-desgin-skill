# System Design Skills for Real Projects

**12 portable, source-linked Agent Skills**: one practical skill for each of the [11 lessons in Eric Tech's system-design video](https://www.youtube.com/watch?v=v3yiCJl77U8), plus a project-intake skill that asks the right questions before building. They guide an AI coding assistant through the existing code, consequential product decisions, a small implementation, failure cases and evidence-based verification. They don't require an API key, runtime service or copied textbook.

## Install

| AI coding assistant | Project installation |
| --- | --- |
| Claude Code | Clone this repo into your project (skills are in `.claude/skills/`), **or** copy the individual directories from this repo's `.claude/skills/` into your project's `.claude/skills/` |
| Cursor | Copy the individual skill directories from `.claude/skills/` into your project's `.cursor/skills/` |
| VS Code / GitHub Copilot | Copy the individual skill directories from `.claude/skills/` into your project's `.github/skills/` |
| Other agents implementing [Agent Skills](https://agentskills.io/specification) | Copy each `SKILL.md` directory into that agent's documented project-skill location |

**Copy files rather than link to this repo:** skill files are independent; an installed skill must contain its own `SKILL.md`. Don't copy `.claude/settings*.json`, which are local and not part of the provider. To use an individual skill with Claude Code, install just its folder and type `/project-intake` (or ask a matching question); Cursor and VS Code can select the skill from its description. Restart or refresh skill discovery if your editor doesn't find a newly installed folder.

Alternatively, if you use the [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md), preview first, then install the skills for your selected agents **from your project root**:

```sh
npx skills add maharsh-tech/system-desgin-skill --list
npx skills add maharsh-tech/system-desgin-skill --agent claude-code cursor --skill '*' --yes
```

The CLI commands download and run a third-party installer; review a skill before installation and use the manual copy option if you prefer. In a local smoke test the CLI discovered all 12 skills, installed `project-intake` under `.agents/skills/` and linked it into `.claude/skills/`; it did **not** make an independent `.cursor/skills/` copy. The selected Cursor agent uses the shared skills directory in that CLI installation mode. Manual install locations are documented by [Claude Code](https://code.claude.com/docs/en/skills.md#where-skills-live) and [VS Code Copilot](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference#_skill-locations). For Cursor, see its [Agent Skills announcement](https://prod.cursor.com/changelog/2-4) and confirm the location against your editor version.

## Pick a skill

| Lesson | Skill | What it does |
| --- | --- | --- |
| Start here | [`project-intake`](.claude/skills/project-intake/SKILL.md) | Inspect a project and ask only decisions that change its design |
| 1 · 2:27 | [`system-basics`](.claude/skills/system-basics/SKILL.md) | Trace client → API → data and trust boundaries |
| 2 · 3:42 | [`design-qualities`](.claude/skills/design-qualities/SKILL.md) | Make reliability, scalability, maintainability measurable |
| 3 · 5:51 | [`failure-modes`](.claude/skills/failure-modes/SKILL.md) | Identify and test failures, retries and recovery |
| 4 · 6:58 | [`safe-delivery`](.claude/skills/safe-delivery/SKILL.md) | Release gradually with compatible migrations and rollback |
| 5 · 7:54 | [`scale-on-demand`](.claude/skills/scale-on-demand/SKILL.md) | Measure first, then choose capacity, cache, queue or partition |
| 6 · 9:17 | [`data-model-choice`](.claude/skills/data-model-choice/SKILL.md) | Choose SQL/document modeling from invariants and queries |
| 7 · 10:44 | [`transactions-concurrency`](.claude/skills/transactions-concurrency/SKILL.md) | Keep concurrent writes and side effects correct |
| 8 · 12:02 | [`query-indexes`](.claude/skills/query-indexes/SKILL.md) | Measure and add only useful indexes |
| 9 · 13:09 | [`storage-engines`](.claude/skills/storage-engines/SKILL.md) | Inspect WAL, LSM/B-tree behavior and durability |
| 10 · 14:37 | [`specialized-data-stores`](.claude/skills/specialized-data-stores/SKILL.md) | Decide when search, time series or analytics needs a new store |
| 11 · 15:25 | [`service-boundaries`](.claude/skills/service-boundaries/SKILL.md) | Keep a modular monolith or extract a service safely |

**Example prompts** (the skill should inspect *your* repo, not hallucinate requirements):

```text
/project-intake I have a bootstrap project for a booking app. Ask only the questions
that change its architecture, then build the smallest production-ready booking flow.

/transactions-concurrency Two buyers may reserve the last seat. Inspect my schema
and code, fix the race using my existing database, and add a concurrent test.

/scale-on-demand Playback metadata is slow under load. Measure the bottleneck
before suggesting a cache, queue or additional servers.
```

Each skill is a focused workflow, not a bundled chatbot or an automated guarantee of production readiness. Read and adapt its recommendation to the codebase, execute the proposed checks, and review high-impact changes before deploying.

## Source policy and validation

The [source map](docs/source-map.md) ties lessons to timestamped video chapters and to first-party engineering documentation. The [*Designing Data-Intensive Applications* publisher page](https://www.oreilly.com/library/view/designing-data-intensive/9781098119058/), [Google SRE](https://sre.google/sre-book/table-of-contents/), [book-to-skill](https://github.com/virgiliojr94/book-to-skill) and the [system-design reading list](https://github.com/ajaydubey777/SystemDesignArchitecture) are **references, not material copied into this repository**. External books, transcripts, PDFs, archives and projects retain their own copyright and terms.

```sh
python -I -m unittest discover -s tests -v
```

The tests check skill structure, curriculum coverage, references and distribution safety; they cannot prove an LLM's answer or a real product will be correct. Test your own app and its actual failure cases. Contributions should include a user problem, decision trade-offs, verification/failure case and a primary source. The existing [MIT license](LICENSE) applies to the original files in this repository only.
