"""Capture a single PNG by default. A sequence requires --sequence."""
import argparse
import base64
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
FPS = 30
DURATION = 38
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("destination", type=Path)
parser.add_argument("--time", type=float, default=16.75)
parser.add_argument("--quality", choices=["preview", "max"], default="preview")
parser.add_argument("--browser", choices=["chrome", "msedge", "chromium"], default="chrome")
parser.add_argument("--sequence", action="store_true")
options = parser.parse_args()
if not 0 <= options.time <= DURATION:
    parser.error("Time outside the shot")
output = options.destination
if options.sequence:
    output.mkdir(parents=True, exist_ok=False)
elif output.suffix.lower() != ".png" or output.exists():
    parser.error("Choose a new .png file")
else:
    output.parent.mkdir(parents=True, exist_ok=True)

with sync_playwright() as engine:
    channel = None if options.browser == "chromium" else options.browser
    browser = engine.chromium.launch(channel=channel, args=["--use-gl=angle"])
    page = browser.new_page(offline=True, viewport={"width": 1920, "height": 1080})
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
    page.goto((ROOT / "assets" / "sunlit-ridge.html").as_uri(), timeout=240000)
    if errors:
        raise RuntimeError("\n".join(errors))
    page.wait_for_function("typeof window.seek === 'function'", timeout=180000)
    page.evaluate("index => document.querySelector('#quality').selectedIndex = index",
                  int(options.quality == "max"))
    frames = range(DURATION * FPS) if options.sequence else [0]
    for index in frames:
        seconds = index / FPS if options.sequence else options.time
        path = output / f"{index:05d}.png" if options.sequence else output
        data = page.evaluate("""async seconds => {
            await window.seek(seconds);
            const canvas = document.querySelector('canvas[data-biome]');
            const context = canvas.getContext('webgl2');
            const pixels = canvas.toDataURL('image/png');
            if (canvas.width !== 1920 || canvas.height !== 1080 ||
                context.isContextLost() || context.getError() !== context.NO_ERROR)
                throw Error('Invalid WebGL frame at ' + seconds);
            return pixels.split(',')[1];
        }""", seconds)
        if errors:
            raise RuntimeError("\n".join(errors))
        with path.open("xb") as file:
            file.write(base64.b64decode(data, validate=True))
        print(path, seconds, page.locator("#stats").text_content(), flush=True)
    browser.close()
