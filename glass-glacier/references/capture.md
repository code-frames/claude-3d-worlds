# Capturing Glass Glacier

Open [the HTML](../assets/glass-glacier.html) directly for playback. The optional [helper](../scripts/render.py) uses Python 3.10+, Playwright and installed Chrome. Run from the skill directory. Use a fresh path outside the package. Setup may need network access. Capture runs offline.

```sh
python -m pip install playwright
python scripts/render.py ../glass-glacier.png --time 26.5 --quality preview
```

For Edge add `--browser msedge`. For bundled Chromium run `python -m playwright install chromium` once and add `--browser chromium`. Choose `--quality max` for higher sampling. Use the same browser, GPU, quality and installed fonts for comparisons. Lettering depends on local font coverage. GPU rounding can vary.

For a variant copy the entire directory and edit its HTML under the same name. If changing duration update DURATION in the copied helper, the slider, rail bounds, event gates and shader clamps. Keep 30 fps unless sample timing and frame-based noise have been retimed.

## Optional full movie

Run only for a requested video. Allow room for 1140 PNGs. Use FFmpeg with libx264 on PATH. The example uses preview quality.

```sh
python scripts/render.py ../glass-glacier-frames --sequence --quality preview
ffmpeg -n -framerate 30 -start_number 0 -i "../glass-glacier-frames/%05d.png" -frames:v 1140 -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -crf 13 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart -an ../glass-glacier.mp4
```

## Other automation environments

Wait for `window.seek`. Set `document.querySelector('#quality').selectedIndex` to 0 for Preview or 1 for Max. Await `window.seek(i / 30)` and read `document.querySelector('canvas[data-biome]').toDataURL('image/png')` in the same page evaluation. Never record the monitor or use wall-clock playback for export. Capture indices 0 through 1139. The endpoint at 38 s is for comparison only.

For verification compare pixels at 26.5 → 1 → 26.5 seconds. Inspect both sides of cuts and the endpoint separately. Repeat with float render targets disabled if testing fallback. Check for numbered shader errors and lost WebGL contexts. If a frame repeats unexpectedly check the index and await seek before reading. Preserve any failed frame and report its time.
