# Set up the toolkit

## Install the local pieces

Open the repository itself in your coding agent. Install Python 3.10+ and FFmpeg with FFprobe for the sample. FFmpeg needs libx264 and drawtext. Add Blender for 3D and a compatible Node runtime only for npm-based tools. Launch the shell from the repository root. Run `python tools/studio.py doctor` and confirm missing commands by version or absolute executable path. On headless installations pass a local font with `preview --font path/to/font.ttf`.

The portable route is to ask any shell-capable agent to read AGENTS.md and the chosen skill from this checkout. To enable automatic discovery in another project, copy the full checkout into that project as a separate directory and use explicit file loading, or copy the skill directories into the native skill root and also provide the checkout path for shared docs and tools. Preserve existing skill folders and client config. Native discovery and ability to execute subprocesses are separate capabilities.

| Client | Project skill discovery | Enable and check |
|---|---|---|
| Codex | `.agents/skills/<name>/SKILL.md` | Discover skills or explicitly select the name and give Codex the repo root. Inspect MCP with `codex mcp list`. [Skills](https://developers.openai.com/codex/skills) · [MCP](https://developers.openai.com/codex/mcp) |
| Claude Code | `.claude/skills/<name>/SKILL.md` | Invoke a skill with `/skill-name` where supported. Inspect MCP with `claude mcp list`. [Skills](https://code.claude.com/docs/en/skills) · [MCP](https://code.claude.com/docs/en/mcp) |
| Gemini CLI | `.gemini/skills/<name>/SKILL.md` | Check with `/skills list`, then request the named workflow. Inspect MCP with `gemini mcp list`. [Skills](https://geminicli.com/docs/cli/skills/) · [MCP](https://geminicli.com/docs/tools/mcp-server/) |
| Other agents and model APIs | Explicitly supply a skill file and task-scoped references | Implement tools in the host and grant only the paths and actions required. A browser-only chat can plan and review supplied files where supported. Local execution requires a shell, trusted connector or worker. [Agent Skills specification](https://agentskills.io/specification) |

## Forma and Blender

Choose a reviewed upstream release. The attached archive identified itself as `forma-3d@0.4.5`. Verify your selected release and its provenance before executing it. For a native source build, follow upstream Cargo directions and use installed `forma` and `forma-mcp` on PATH. The npm route uses WASM. Working from a checked-out upstream release also gives you the language grammar, examples and current integration notes. [Forma releases](https://github.com/wrong-nebula/forma/releases) · [Forma agent setup](https://github.com/wrong-nebula/forma/blob/main/docs/agent-setup.md)

Save a small model as `prop.forma` in an isolated project folder:

```text
units("mm")
prop = box(150, 80, 12)
  | bevel(all, 2)
```

```sh
forma spec
forma eval --strict --critique --out prop.glb --render prop.png prop.forma
forma lint prop.forma
blender --version
blender -b --python-exit-code 1 --python examples/animate_prop.py -- prop.glb prop.blend
```

Run the sample from the toolkit root or use absolute paths for the Blender script and GLB. The agent terminal must use the project directory so relative paths point at the same place. Verify the GLB in Blender using File → Import → glTF 2.0. Check dimensions and origin in the Transform panel. Animate the object or its parent, place a camera, set output FPS and range to match the timeline and export an image sequence. For headless output from a saved scene, use `blender -b shot.blend -o //renders/frame_ -F PNG -a`. Keep per-revision render directories. [Blender CLI](https://docs.blender.org/manual/en/latest/advanced/command_line/arguments.html)

## MCP setup

Add only the transport you want. Use native stdio commands to avoid package downloads during client startup. For npm/WASM, use an audited, pinned package and a controlled working directory. Keep one session per project where practical.

```sh
codex mcp add forma -- forma-mcp
claude mcp add --transport stdio --scope local forma -- forma-mcp
gemini mcp add forma forma-mcp
```

Generic stdio settings example:

```json
{
  "mcpServers": {
    "forma": {
      "command": "npx",
      "args": ["-y", "--package=forma-3d@0.4.5", "forma-3d-mcp"]
    }
  }
}
```

Merge the single server into the client's MCP settings. In Codex, use its CLI or the `[mcp_servers.forma]` TOML section and put the launcher in `command` and the array in `args`. If a Windows host fails to launch the npm shim, use the native executable or an absolute Node executable with the verified package entrypoint. Restart and list tools. Start with upstream tool discovery, then strict eval of one part, inspect dimensions/manifold status, export a GLB and import into Blender. Forma exposes eval, inspect, transaction and export operations. Use only schema fields advertised by the running server. Keep backups before edits to shared scenes.

## Connector choices

| Need | Local baseline | Optional client connector or integration |
|---|---|---|
| Design assets | SVG, PNG, approved typography and screenshots | Figma for frames and component inspection. Check file scope, and verify that the server advertises the required read or write tools. |
| Render motion | Timeline plus browser/FFmpeg, Blender via CLI, or an NLE project | Use a vetted local server if interactive scene control is necessary. Treat Blender scripts and addons as executable. |
| Video editing | Resolve/Premiere editables plus standard media exchange and FFmpeg | OpusClip or another authorized editing connector where its available actions fit the job. |
| Image or video generation | Real brand media and procedural layers | A client-supported image/video provider such as fal if the user opts in. Verify cost, output rights and privacy. |
| Media storage | Local files and a versioned delivery folder | A project-scoped Drive or Dropbox connection for authorized reads and uploads. |
| Voice and music | User audio, public-domain or appropriately licensed stock, or a local synth | A user-authorized voice or music service. Confirm voice rights and budget before generation. |
| Review and publishing | Export local review files | Client-approved GitHub, Drive or video publishing connector. Confirm the account, destination and visibility. |

For each connector, discover it using the client's native catalog, verify provider and account, grant the smallest scope, try a read-only test, then exercise the intended authorized write on a disposable project. If a connector is missing, use local tools or hand off a standards-based artifact. Credentials, uploaded assets and remote resources belong outside public Git.

## Assemble and hand off an editable ad

Use one project folder with a source subfolder for Forma and Blender files, a media subfolder for image sequences, UI captures and audio, and a separate exports folder. In Resolve or Premiere create a 24 fps landscape sequence and add the imported hero image sequence as a single clip interpreted at 24 fps. Keep the original Blender source with the media. Insert the clip or its selected range at the planned shot marker, add UI footage and editable titles on separate tracks, then place sound and captions at the timeline markers. In Resolve, check that numbered stills were imported as a sequence. In Premiere, choose Image Sequence on the first numbered file.

Duplicate the edit for portrait, change the sequence to 1080 × 1920, and reframe each shot manually. Reflow native titles and captions and reposition the visual focus. Render a portrait Blender camera pass if cropping the landscape product shot clips the silhouette. Export both sequences with their tested titles, captions and audio, and include the NLE project or an approved interchange file. Reopen a duplicate project from the delivery folder and verify that it relinks and plays without reading scratch paths.