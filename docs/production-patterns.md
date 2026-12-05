# Production patterns

## Story, selling and editorial rhythm

| Problem | Technique | Verify |
|---|---|---|
| The viewer misses the point | Open on the deliverable, consequence or product action. Use a visible result as proof. | Scan the first seconds muted and on a small screen. |
| Several steps feel like separate slides | Carry one shape, direction, color or cursor target through the transition. Hold action and reaction in the same eyeline. | Step through the overlap and check the viewer always has a target. |
| Story becomes a feature list | Build a problem, focused action and earned result. Cut repetitive coverage. | Read only the on-screen claims in sequence. |
| An edit feels mechanical | Use action cuts, J/L cuts, cutaways and a rhythmic rest before the payoff. | Listen without picture, then watch muted. |
| Speed ramp calls attention to itself | Align speed keys to physical actions, try optical flow only where interpolation survives occlusions. | Step through edges, hands, text and fast crossings. |

## Motion and compositing recipes

- **Kinetic type** — Block the sentence hierarchy and line breaks first. Reveal whole words or meaningful groups. Use tracking, baseline, opacity and a soft matte independently. Reserve pronounced overshoot for expressive beats.
- **UI reveal** — Position the cursor up front, lead the eye to the interaction, sync the component response to contact, then hold the new state. Keep data-driven bar charts anchored to their baseline and labels legible under perspective.
- **2.5D parallax** — Layer foreground, subject and background. Move a virtual camera on a continuous path. Preview from the extremes and inspect clipping, texture resolution and stacking order.
- **Shape morph** — Match path order and winding, set corresponding contour anchors and stage the secondary elements. Check intermediate topology and spacing.
- **Character motion** — Separate artwork into lapped layers, establish joints and pin restraints, block silhouettes, then add anticipation, follow-through and overlap. Check for holes at bends and support pivots through contact.
- **Tracking and screen replacement** — Pick planar tracking for rigid screens, a camera solve for scene depth and roto for foreground crossings. Keep lens distortion, motion blur, grain, reflections and brightness consistent with the source.
- **Glow, blur and finish** — Grade primary contrast first. Mask glow to meaningful highlights, match blur to actual movement and shutter, and add grain at final output scale. Grade UI and brand swatches against their approved appearance after transform.
- **Node and layer hygiene** — In Fusion, keep branches explicit and inspect Merge foreground order, masks and alpha. In After Effects, trim precomps, expose a small set of controls and verify nested color and collapse settings. Animate handoffs with shared controller values where that improves revisions.
- **3D product reveal** — Block the silhouette from orthographic references and set the model pivot before making camera moves. Use broad area reflections for gloss, choose depth of field after framing, and isolate accents as separate passes if they need editorial control.
- **Match into live footage** — Identify the target frame and match scale, perspective, orientation and screen direction. Blend using occlusion or shape continuity. Compare both directions across the cut and inspect edge treatment.
- **Posterized animation** — Choose the pose cadence as a creative decision. Render at the delivery rate, hold poses on intentional boundaries and place audio transients on their first visible frame.

## Finishing checklist

1. Confirm proxy/original relink, handles, frame cadence, shot order and final frame.
2. Read all copy at delivery size. Check captions, UI contrast, platform overlays and CTA safe areas in each aspect ratio.
3. Check creative playback at normal speed. Inspect painful edges frame by frame. Measure video/audio durations and peaks and listen for clipping, masking or changes in apparent loudness.
4. Verify color-space handling and alpha in the target tool. For final files, record codec, dimensions, frame rate, duration and track layout from FFprobe or the NLE.
5. Deliver versioned masters and any editables, captions or audio stems requested. Document rights and substitutions.
