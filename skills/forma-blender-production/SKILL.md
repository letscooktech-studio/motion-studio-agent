---
name: forma-blender-production
description: Model procedural 3D assets with Forma, inspect geometry, and animate, light, render and composite the result in Blender.
---

# Forma and Blender production

1. Read [the Forma setup and transport guide](../../docs/setup.md#forma-and-blender). Establish units, axes, silhouette, reference dimensions and intended pivot before modeling.
2. Use Forma for procedural geometry, reusable parts, booleans and quick orthographic views. Inspect installed schemas using `forma spec` and MCP discovery. Validate with strict evaluation, geometry inspection and multiple views. Keep separate solids where animation or material assignment needs separate objects. Use transactional snapshots for risky revisions.
3. Export GLB for scene handoff. In Blender validate scale, normals, origins, mesh separation, orientation, material response and UVs. Save a versioned .blend. Prefer real product references for silhouette, details and material.
4. Rig transforms with a root and clean pivots. Choose camera framing, easing and focus against the storyboard. In the graph editor inspect curves for unwanted overshoot and derivative jumps. Test motion blur and reflections from representative camera angles. Light to reveal form and use a controlled background.
5. Render a short proxy or contact sheet before the final sequence. Render final frames to a fresh image sequence, with a transparent background or passes where compositing needs them. Resume only when scene, assets and render settings match. Composite and verify alpha interpretation, color transforms, edge integration, grain and shadows.
6. Review one full shot at delivery timing and check the final encoded sequence for missing frames and incorrect color. Return the source procedure, geometry, .blend and video where requested.

Forma's studio renderer supplies model previews. Blender's timeline, material system and render engine handle finished animation.
