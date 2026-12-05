# Motion Studio Agent

![LetsCookTech Open Source Team banner](docs/brand/team-banner.png)

Go from brief and storyboard to an editable motion project with eight agent skills. Try the [sample](#quick-start), explore the [skill library](#skill-library), or watch the [local showcase](#motion-showcase).

[Meet the team (MP4)](docs/brand/team-intro.mp4) · [Explore the studio](https://github.com/letscooktech-studio)

**Eight production skills for turning a video brief into an editable, reviewable deliverable.**

Plan the film in Codex, Claude Code, Gemini CLI, or another skill-aware agent. Use a frame-based timeline to review pacing, build the designed shots in a browser renderer, Blender, or an NLE, then conform and verify the export.

[Quick start](#quick-start) · [Skill library](#skill-library) · [Agent setup](docs/setup.md) · [Premium walkthrough](docs/premium-production.md)

![A blue beveled prop from the included Forma-to-Blender example, rendered under studio lighting](docs/media/hero-prop.png)

*Sample frame from the editable Blender prop. The source model and scene-building script are included.*


## Motion showcase

[![Preview of the Motion Studio Agent showcase](docs/brand/motion-studio-showcase.jpg)](docs/brand/motion-studio-showcase.mp4)

[Watch or download the 12-second Relay Grid demo (MP4)](docs/brand/motion-studio-showcase.mp4). A rotating signal network, animated queue sorting, cursor-driven incident selection and a routed assignment show a fictional product workflow. All 360 frames and the original sound cues were generated locally.

Reproduce it with the [Python renderer](examples/render_showcase.py), Python with Pillow and NumPy, FFmpeg on PATH, and a local TrueType font.

~~~sh
python examples/render_showcase.py relay-grid.mp4 /path/to/font.ttf
~~~

## Quick start

Open the checkout in your agent. Python 3.10+ and FFmpeg with `drawtext` and `libx264` are needed for the local preview.

```sh
python tools/studio.py doctor
python tools/studio.py validate examples/premium-launch.json
python tools/studio.py preview examples/premium-launch.json relay-grid-review.mp4
```

The sample produces a **44-second, six-shot title-card animatic at 30 fps**. To review portrait framing and copy, add `--format vertical` and use a new output filename. See [setup and font troubleshooting](docs/setup.md).

Try this in your agent:

> Use studio-direction and cinematic-saas-art-direction to adapt the Relay Grid sample for my product. Create a six-shot storyboard with one proof point per shot, build a timing preview, and give me a shot list I can hand to a Blender artist and an editor.

## Skill library

| Skill | Use it for |
| --- | --- |
| [Studio Direction](skills/studio-direction/SKILL.md) | Briefs, shot IDs, storyboards, animatics, review and delivery |
| [Video Postproduction](skills/video-postproduction/SKILL.md) | Editorial, proxies, conform, grade, audio, captions and export |
| [Motion Graphics](skills/motion-graphics/SKILL.md) | Typography, shapes, compositing, 2.5D and transitions |
| [SaaS Ad Production](skills/saas-ad-production/SKILL.md) | Product storytelling, feature proof, hooks, CTAs and variants |
| [Cinematic SaaS Art Direction](skills/cinematic-saas-art-direction/SKILL.md) | Reference analysis, look development, hero objects and camera continuity |
| [Product Interaction Choreography](skills/product-interaction-choreography/SKILL.md) | Cursor paths, state changes, card sorting and timed visual feedback |
| [Forma and Blender Production](skills/forma-blender-production/SKILL.md) | Procedural modeling, GLB handoff and editable 3D scenes |
| [Shader Rendering and Finishing](skills/shader-render-finishing/SKILL.md) | WebGL and Blender shot capture, profiling, compositing and mastering |

## From brief to master

1. **Plan** the promise, proof and CTA. Assign stable shot IDs and frame ranges.
2. **Review** the title-card animatic and check representative style frames.
3. **Build** the designed shots with the renderer or editor that fits each one. Use Forma for procedural models and Blender for editable 3D animation.
4. **Deliver** format-specific compositions, captions, audio and an editable handoff. Probe the output and review it at playback speed.

The included CLI validates timelines and creates silent timing previews. Finished scene design, animation, sound and editorial conform happen in your chosen production tools. See the [production patterns](docs/production-patterns.md) and [editable handoff instructions](docs/setup.md#assemble-and-hand-off-an-editable-ad).

## Agent and tool setup

The repository includes instructions for **Codex, Claude Code, and Gemini CLI**, plus a portable path for other agents. The [setup guide](docs/setup.md) covers local execution, optional Forma MCP connections, Blender, and connector selection. Forma, Blender and any paid or remote service are optional upstream tools.

## Verify and contribute

```sh
python -m unittest discover -s tests -v
```

When contributing a skill, include a realistic invocation, explain its inputs and outputs, and identify the validation an agent can actually perform. Keep examples reproducible with original or redistributable assets.

## License and sources

Original repository materials are available under [Apache-2.0](LICENSE). See [source notes](docs/sources.md) for course and reference attribution. Forma is a separately installed GPL-3.0-or-later project. Third-party course files and reference artwork are outside this repository.
