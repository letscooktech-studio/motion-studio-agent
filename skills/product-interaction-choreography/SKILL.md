---
name: product-interaction-choreography
description: Animate credible software interactions, curved cursor travel, card sorting, progress rewards, query results and event-synced feedback for product demos.
---

# Product interaction choreography

- Map a real product interaction to entry, hover, press, state change, settle and proof. Put those events on integer frames. The pointer reaches the target before the state changes. If the result is asynchronous, keep a meaningful loading state and mark any compression of time that could mislead.
- Give the cursor a deliberate curve and a decelerating arrival. Use small press feedback and a bounded spring for supporting widgets where it suits the brand. Preserve the hit location through any panel tilt or camera movement.
- Reorder cards using persistent IDs and old/new slot positions. Update their display from the same time base as the data state. Verify stable ordering for ties, sensible layering during overlaps and no disappearing row labels.
- For progress, tie the fill and number to one progress value. Trigger the reward on completion. Keep its particles off the number and independent of the underlying UI.
- For search, let copy become readable before submission. Time connectors or traveling markers to their destination and reveal each result after its arrival. Keep input, progress and result distinguishable without color alone.
- For kinetic type use timed reveals by word or glyph where the language supports it. Preserve shaping for complex scripts. Stop background drift or reduce parallax during critical reading beats where it helps.
- Scrub near trigger frames, seek out of order and replay. Recheck state continuity, readable hover and click feedback, audio alignment and portrait framing.

Use [premium production](../../docs/premium-production.md) for timing contracts and handles.
