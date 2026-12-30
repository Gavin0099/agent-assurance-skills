# Game-art assurance candidates (2026-12-30)

Three independent, original assurance skills map ten upstream production workflows. They complement the existing PR and agent acceptance skills by evaluating art evidence before a game accepts it. They are not forks or bundled generation tools. The baseline released Community v0.1.0 package remains restricted to the original two skills.

| Candidate | Upstream | Status |
| --- | --- | --- |
| [hd2d-world-builder-assurance](../skills/hd2d-world-builder-assurance/SKILL.md) | [hd2d-world-builder @ 8d500473](https://github.com/Return7-T/hd2d-world-builder/blob/8d5004738401c7059b8a307de8f759d4f049c888/skills/hd2d-world-builder/SKILL.md) | Document-reviewed candidate |
| [nb3-pixel-craft-assurance](../skills/nb3-pixel-craft-assurance/SKILL.md) | Four NB3 workflows at [4735224b](https://github.com/cayden970207/nb3-pixel-craft/blob/4735224b41d8a8e888bca3c7c32e063b5e872add/README.md) | Document-reviewed candidate |
| [agent-sprite-forge-assurance](../skills/agent-sprite-forge-assurance/SKILL.md) | Five Forge workflows at [b04eff28](https://github.com/0x0funky/agent-sprite-forge/blob/b04eff2879d7197150dc0cc62ced638d3f0ddeb8/README.md) | Document-reviewed candidate |

See each skill's local reference for full pins, paths, scope, licenses and limits. Original upstream software remains available at those repositories; consult pinned documentation and review code before any separately authorized installation or execution. We do not include any artwork, models, generated media, executables, external APIs or credentials. No upstream developer's game artwork is copied.

## Try from a candidate checkout

Inspect the checkout before use. For local skill discovery/copy, use the supported skills CLI and an explicit selector, e.g. `npx skills@1.9.0 add /path/to/candidate-checkout --skill agent-sprite-forge-assurance -a codex -a claude-code --copy --yes`. Substitute either of the other two names or use one agent destination. The command is an unexecuted installation example; use it yourself only after reviewing the candidate. This is not a new released archive or a registry listing.

Example request: "Use agent-sprite-forge-assurance to evaluate this supplied manifest, approved master and actual engine video. Read-only; no API calls. Tell me which requirements have evidence and what remains blocked."

## Validation and acceptance plan

- Structural validation: each candidate has compatible frontmatter, local report/reference files, and independently resolvable, full pinned upstream links. Existing v0.1.0 build allowlist and archive payloads remain unchanged.
- [Fixed evaluation cases](../tests/evaluations/game-art-assurance-cases.md) establish the expected result before a model trial. They are unexecuted behavioral fixtures, not a reported pass rate. Run standalone installs and independent baseline/skill trials in isolated Codex and Claude Code sessions; capture actual side effects, tokens, elapsed time, and reviewer effort.
- For a real consumer, use consenting original assets in a bounded scene or animation pilot. Numeric QA and parse/export results cannot replace a normal-speed visual review, target import/device measurements, rights and human experience acceptance.
- No automatic provider calls, API keys, subscriptions, installation scripts, runtime modules, new AGF policy or publication. Review the candidate before modifying the frozen v0.1.0 release scope. Re-evaluate upstream at a new pin and repeat the affected test cases; do not silently update to a moving branch.
