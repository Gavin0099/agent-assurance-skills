# Pinned upstream reference and scope

Reviewed 2026-12-30: [0x0funky/agent-sprite-forge at b04eff2879d7197150dc0cc62ced638d3f0ddeb8](https://github.com/0x0funky/agent-sprite-forge/blob/b04eff2879d7197150dc0cc62ced638d3f0ddeb8/README.md), [MIT license](https://github.com/0x0funky/agent-sprite-forge/blob/b04eff2879d7197150dc0cc62ced638d3f0ddeb8/LICENSE), [third-party notices](https://github.com/0x0funky/agent-sprite-forge/blob/b04eff2879d7197150dc0cc62ced638d3f0ddeb8/THIRD_PARTY_NOTICES.md) and [known limitations](https://github.com/0x0funky/agent-sprite-forge/blob/b04eff2879d7197150dc0cc62ced638d3f0ddeb8/docs/known-limitations.md).

| Upstream skill | Use | Required evidence before accepting |
| --- | --- | --- |
| [generate2dsprite](https://github.com/0x0funky/agent-sprite-forge/blob/b04eff2879d7197150dc0cc62ced638d3f0ddeb8/skills/generate2dsprite/SKILL.md) | Master still, sprite sheets, frames, props/FX, engine export | Approved identity, keying/slicing/registration, QA and actual visual review. |
| [video2dsprite](https://github.com/0x0funky/agent-sprite-forge/blob/b04eff2879d7197150dc0cc62ced638d3f0ddeb8/skills/video2dsprite/SKILL.md) | One clip per action, registration, looping, PNG fallback and transport | Master hash, source clip, clip timing geometry/contact, alpha and playback in actual target. |
| [generate2dmap](https://github.com/0x0funky/agent-sprite-forge/blob/b04eff2879d7197150dc0cc62ced638d3f0ddeb8/skills/generate2dmap/SKILL.md) | Scene layouts, collision, parallax, HD-2D plates and previews | Layout/collision check, painted art alignment, visibility, actual engine if claimed. |
| [generate2dmedia](https://github.com/0x0funky/agent-sprite-forge/blob/b04eff2879d7197150dc0cc62ced638d3f0ddeb8/skills/generate2dmedia/SKILL.md) | Capture available routes, image/video provision, receipts and cost estimates | Exact authorized route, model and asset hash/receipt; compare cap and actual spend evidence; no auto-fallback. |
| [codeart2d](https://github.com/0x0funky/agent-sprite-forge/blob/b04eff2879d7197150dc0cc62ced638d3f0ddeb8/skills/codeart2d/SKILL.md) | Explicit code-drawn sprites, props, rigs or effects; fallback only when separately authorized | Declared source, spec and renderer version, seam/geometry test; no claim of image-model art. |

Upstream advertises image/video provider routes through local authenticated CLIs or optional APIs; this is not proof that any host subscription supports them or has zero cost. Its route order may select configured APIs; never run generation on that default without verifying authorization.

The upstream limitations explicitly distinguish numeric checks from visual approval, report local platform coverage and state that most engine imports are parse-level, browser playback is not hardware/iPhone playback, and painted scene art is not checked against collision by default. Do not enlarge claims beyond the exact observed tool/version/platform.

MIT covers upstream code/docs, not automatically generated media or all optional third-party routes/assets. Check notices and provider terms separately. These original assurance instructions link to, but do not vendor, upstream tools, dependencies, schemas, art, examples, installer or credentials. No live generation or platform qualification claimed.
