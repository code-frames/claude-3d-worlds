# Cinematic biome skills

Each folder is independent. Open its HTML in a WebGL2 browser to watch a silent procedural short. Use Space for playback and H for the monitor. If playback lags, jump to a beat or capture a still. The offline exporter samples by time and does not depend on playback speed.

| Skill | Sample | Camera signature | Preview |
|---|---|---|---|
| [Sunlit Ridge](sunlit-ridge/SKILL.md) | [Forest](sunlit-ridge/assets/sunlit-ridge.html) | Broadside wipe, meadow chase and stream skim | [16.75 s](sunlit-ridge/references/view.jpg) |
| [Amber Dunes](amber-dunes/SKILL.md) | [Desert](amber-dunes/assets/amber-dunes.html) | Ridge swing, ground skim and vortex orbit | [16.5 s](amber-dunes/references/view.jpg) |
| [Glass Glacier](glass-glacier/SKILL.md) | [Ice](glass-glacier/assets/glass-glacier.html) | Mirror crossing, plunge and aurora tilt | [26.5 s](glass-glacier/references/view.jpg) |
| [Neon Rain](neon-rain/SKILL.md) | [City](neon-rain/assets/neon-rain.html) | Asphalt macro, street pursuit and banked climb | [17.95 s](neon-rain/references/view.jpg) |
| [Cloud Sea](cloud-sea/SKILL.md) | [Sky](cloud-sea/assets/cloud-sea.html) | Breach, tunnel slalom and shockwave | [23.6 s](cloud-sea/references/view.jpg) |
| [Night Forest](night-forest/SKILL.md) | [Woodland](night-forest/assets/night-forest.html) | Pond approach, double orbit and bark wipe | Seek to 14.5 s |

## Use with a coding assistant

Clone this repository or copy a complete biome folder into your workspace. Give your coding assistant access to the folder and point it to the biome’s `SKILL.md`. All links are relative. If your tool supports automatic skill discovery, you can also place the folder in its skills directory.

For chat tools without workspace access, attach the skill instructions, the HTML and the relevant guides from `references/`. An assistant can explain or edit the source from those files. Rendering requires access to a WebGL2 browser. The optional capture script also requires Python and Playwright.

- “Read amber-dunes/SKILL.md. Reproduce the bundled scene as desert.html and render only one Preview PNG at 16.5 seconds.”
- “Read cloud-sea/SKILL.md and its direction guide. Make an original sunrise canyon. Keep the bank reversals and pressure wave, replace the title and deliver one standalone HTML.”
- “Read glass-glacier/SKILL.md. Export the unchanged sample as a silent 1080p30 movie. Use the capture guide and report the settings.”

## Match the sample

The five main flights run 38 seconds each. The bonus Night Forest flight runs 36 seconds. The HTML is the source for timing, code and visual treatment. The JPGs are downscaled Preview examples. Use the capture guide inside each folder for individual PNGs or a full sequence and FFmpeg encoding. Preserve the selected quality, local fonts, browser and GPU for close comparisons. Capture uses the canvas only. No audio, external art, custom fonts or project files are required for playback.

When linking flights, compare the final exported frame and the separate endpoint to the next opening. Check the warm dust to snow transition especially. It may require a short color match. The examples are independent shots.
