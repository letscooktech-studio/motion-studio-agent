---
name: shader-render-finishing
description: Plan and verify reproducible WebGL or Blender shot renders with glass, emissive detail, atmospheric bloom, HTML overlays and multi-shot mastering.
---

# Shader rendering and finishing

1. Choose native mesh shading, ray tracing or a bounded screen-space shader per subject. Use Blender for realistic light transport and editable 3D scenes. Use browser capture when DOM typography or composited UI requires it. For DOM overlays choose a page-capture path that includes the overlay.
2. Separate opaque depth, translucent material, emissive effects and final overlays. Keep color management and alpha interpretation explicit. Separate particle style from legibility by compositing it behind UI. Test against dark and light backgrounds if supplying transparency.
3. Project thin orbit lines and connectors from 3D curves. Use screen-space antialiasing and sample them at final resolution to catch shimmer. Restrict expensive effects to conservative object bounds, then profile the busiest frame with and without each optimization. Downsample bloom buffers and check halo shape after upsampling.
4. Drive renders by scene time and a fixed seed. Preload resources, use explicit readiness and verify sequential frames against arbitrary seek order. Check CPU and GPU time per frame and run one representative shot before bulk rendering.
5. Use per-shot frame ranges, transition handles and immutable output folders. Record dimensions, rational FPS, color tags, codec and audio layout. Finish cuts or overlaps on the edit timeline. Stream copy is viable for cut-only assemblies with compatible streams and verified joins. Overlaps need a rendered composite.
6. Probe the master and preview, verify total frames and inspect boundaries for duplicates, color shifts and cadence problems. Play the final outputs and spot-check busy moments at 100% size before marking quality review complete.

See [premium production](../../docs/premium-production.md) for the worked example and output profiles.
