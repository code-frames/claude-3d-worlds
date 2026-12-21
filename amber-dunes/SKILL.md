---
name: amber-dunes
description: Build desert flight variants or restore Amber Dunes, including wind-carved sand, sandstone slots, heat refraction, dust plumes and a sandstorm transition. Use for standalone WebGL2 animation, camera choreography, motion blur and offline capture.
---

# Amber Dunes

Resolve paths from this directory. The [working scene](assets/amber-dunes.html) contains all geometry, procedural textures, GLSL, camera controls, animation and grading. It runs offline in a WebGL2 browser. The silent sample lasts 38 seconds at 30 fps, 1920×1080.

## Reproduce the sample

Copy the HTML unchanged to a fresh file. Keep the seeds, timing, quality and effect switches. Open it locally and use Space to play or pause, H for the monitor and the beat buttons to jump. Disable free orbit for capture. Compare the [Preview still](references/view.jpg) at 16.5 s for composition. For a PNG or movie follow [capture instructions](references/capture.md). Produce a single still unless the request calls for more.

## Direct a new shot

1. Read [camera and effects](references/direction.md). Work on a copy. Define the reveal, near miss and recovery in seconds. Preserve duration unless asked to retime.
2. Adjust the path, aim, bank and field of view first. Use the symbol index to move scenery, shadows, collision cues, particle origins and focus with them. Use free orbit to check clearance for eye and subject.
3. Change `BIOME_TITLE` and `BIOME_NUM` before generating the atlas. Update the monitor label separately. Refit glyph spacing, particle mask and focus. For a title-free version disable the title switch and rework aim and focus during the pass.
4. Keep one standalone HTML per shot. Use seeded world-space geometry, raw WebGL2, GLSL ES 3.00 and vanilla JS. Preserve the float-target fallback, shader errors, collapsible monitor and deterministic `window.seek(seconds)`. Leave the version directive on the first line of each shader. Keep external tools outside the HTML.
5. Capture a representative still or the requested range. Report time, quality, changes and checks skipped. A still cannot verify motion or continuity.

Example brief — A wind-scoured red sandstone slot with a low sun and two asymmetrical arches. Widen one bridge and shift the second arch off-axis. Move the approach keys and shadow coverage with it.
