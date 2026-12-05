---
name: motion-graphics
description: Design and animate typography, shapes, UI, illustration, transitions and composites in After Effects, Fusion or a browser renderer.
---

# Motion graphics

- Make two or three style frames to establish type hierarchy, composition and palette. At each beat define what the eye should follow. Move surrounding elements only where they reinforce that focus.
- Use a position graph to shape the path and a speed graph to shape arrival, acceleration and settle. Inspect motion on both sides of each join. Set pivots before animation, then use parent/null controls or Fusion transforms to share movement without duplicating keyframes.
- Build reusable groups for copy, colors and motion controls. In After Effects use precomps, track mattes, nulls and expression controls. In Fusion use MediaIn, Transform, Merge and MediaOut, with masks wired to the intended input. Keep premultiplication explicit at compositing boundaries.
- For morphs, line up silhouettes and match path directions and correspondence. Use a mask or a match cut where topology changes would produce folding. For tracking, check plane or camera solve drift throughout the shot and verify occlusion and grain at edges.
- In a browser scene, derive state from the requested frame or time. Wait for fonts and images before rendering. Use deterministic noise, a stable asset manifest and seekable motion. Sample at the exact output cadence. Use a clean RGBA path for compositing.
- Review normal playback, then step through transition entry, peak and exit. Check readability on a phone-sized preview and in every aspect ratio.

See [production patterns](../../docs/production-patterns.md) for the recipe index.

For real-time 3D mixed with typography and interface overlays, use [shader rendering and finishing](../shader-render-finishing/SKILL.md).
