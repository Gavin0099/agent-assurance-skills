---
name: nb3-pixel-craft-assurance
description: >-
  Review original pixel-art characters, quadrupeds, props, scene tiles and
  paper-doll clothing from Nano Banana 3 pixel craft workflows. Check master
  identity, pose constraints, frame registration, pixel fidelity, source rights,
  batch consistency and target-game contact and presentation.
license: Apache-2.0
---

# NB3 Pixel Craft Assurance

Use approved or user-owned material to review a character, scene, prop or clothing candidate. This skill does not generate images or buy credits; it applies independent evidence checks to supplied or separately authorized outputs.

1. **Select the route.** Use [pinned upstream map](references/upstream.md) for character, scene, prop or paper-doll work. Record project revision, target engine, display scale, intended style, direction count and perspective, master image hash, manifest/geometry, expected frame counts/order, anchors, palette/outline rules, allowed body motions and contact points. Apply true-pixel constraints only to declared pixel art; do not force pixelation or humanoid pose guides onto HD cartoons or nonhuman rigs.
2. **Pilot first.** Evaluate approved master and one representative direction or action before batch approval. For scenes use one tile or graybox area, for clothing a known blank body and one garment. Compare the subsequent sheets to the same master. For multi-character sets assemble a same-scale contact sheet, so mismatched rendering style is visible before accepting the batch. Preserve direction-specific details; mirroring is permitted only where asymmetry is not lost.
3. **Inspect actual grid and motion.** Check exact frame rect/order, pixel size, transparency/alpha and unwanted color spill, registration/anchor, limb proportion, foot or seat contact, loop seam, held item contact and silhouette. Look at actual playback and enlarged pixels; avoid only inspecting a single frame. Specify observed numerical tolerances separately from human identity/style/anatomy judgments.
4. **Extend by route.** For scenes inspect tile seam alignment under one projection and lighting, walkability/occlusion or fixed-stage interaction; for props check footprint and scale, outline retention and visual fit alongside characters; for paper dolls require body version, equal cell map/layer order and correct alignment and occlusion across representative poses. Verify actual target-engine rendering only where observed.
5. **Adversarial samples and report.** Choose a known good sample and relevant negative controls: wrong master, drifting anchor/invalid frame count, fractional rescale, broken tile seam, floating seat, misaligned garment or changed palette. Record which rule catches it, retaining failing evidence. Use [the report](assets/report.md); label each requirement PASS, FAIL, BLOCKED or NOT_RUN. A tool's numeric PASS does not establish identity, animation naturalness, aesthetic fit or legal permission. Unknown rights/cost/target evidence cannot be a release PASS.

## Permission and cost boundary

Default to read-only analysis of user-authorized artifacts. Do not install or run external code, send input images to a provider, request a key, place a paid order, or write user assets unless explicitly authorized for that action, route, budget and output. No automatic batch generation. If execution is authorized separately, verify pinned revision, dependency/sandbox safety, exact cost cap and artifact provenance before a small pilot; wait for user approval before scope/cost expansion. Inspect original bytes/hash, never overwrite accepted master, never commit credentials or copy another game's imagery. Use existing materials when a route is unavailable; mark generation NOT_RUN rather than misrepresenting fixtures.
