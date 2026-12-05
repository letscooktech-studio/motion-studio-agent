# Premium launch film walkthrough

The original Relay Grid example shows a fictional incident-triage product. It uses a cool blue-violet palette, a glass telemetry prism and structured signal paths. The attached PDF informed the approach to reference analysis, hero objects, interaction beats and production checks.

| Shot | Time at 30 fps | Visual and interaction | Review marker |
|---|---|---|---|
| signal-in | 0–6 s | An incident pulse wakes stacked layers inside a prism. A moving highlight carries the cut. | pulse-arrives |
| product-reveal | 6–13 s | Pull back to show the name and a live incident map built from a sparse node grid. Keep a clear reading hold. | title-settled |
| incident-triage | 13–21 s | Three incoming reports rearrange into a severity queue. The pointer opens the top item and reveals its verified state. | incident-opened |
| response-plan | 21–29 s | A 3D response marker locks into a slot. A checklist completes and confirms the next action. | plan-ready |
| ownership | 29–37 s | A signal follows a path across the grid and lands on an owner card. Keep the destination readable before the end card. | route-confirmed |
| end-card | 37–44 s | Match the illuminated edge to the brand lockup. Hold a single CTA before the fade. | cta-visible |

Validate or preview it with the existing CLI.

```sh
python tools/studio.py validate examples/premium-launch.json
python tools/studio.py preview examples/premium-launch.json relay-grid-review.mp4
```

The sample JSON drives title cards and cue markers. Use the shot map to build the designed scenes in the chosen renderer. The source PDF’s UHD 30 fps profile is appropriate when the brief calls for it. For that delivery, use 3840 × 2160 and derive a 1920 × 1080 watch copy at the same cadence. A 44-second constant-rate timeline contains 1,320 frames. For a portrait variant, reframe the hero and reflow the copy at each scene, then check the target platform's safe areas.

For each shot record input assets and rights, renderer and version, final and handle ranges, animation events, intended aspect ratio, color space, alpha handling and render settings. Confirm a technically demanding setup early using an at-size still, then inspect a moving excerpt before the full render. In an overlap, assign one owning shot or composite so the same interaction happens once. After assembly, compare shot boundaries and cue positions with the approved timeline.
