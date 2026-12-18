#!/usr/bin/env python3
"""Build the profile art and release labels. Run with python3 scripts/render.py."""

import json
import os
from pathlib import Path
from string import Template
from urllib.request import Request, urlopen
from xml.sax.saxutils import escape

SCRIPTS = Path(__file__).resolve().parent
OUT = SCRIPTS.parent / "assets"

# Dawn and night share a drawing. GitHub picks the file for the reader's theme.
COLORS = {
    #              light      dark
    "zenith":     ("#45a8cb", "#111630"),
    "sky":        ("#91dbe0", "#292b68"),
    "haze":       ("#ffdaa1", "#9660a1"),
    "horizon":    ("#ff9873", "#ff907d"),
    "glow":       ("#ffce6f", "#8cdfff"),
    "cloud":      ("#fff6cf", "#67538f"),
    "shade":      ("#ffba88", "#443d77"),
    "distant":    ("#e59580", "#94548c"),
    "blocks":     ("#ad8293", "#714686"),
    "roof":       ("#fff5cd", "#ffdfc0"),
    "windows":    ("#ffe3a5", "#ffb490"),
    "beacon":     ("#e74c59", "#ff597c"),
    "tower":      ("#454067", "#231b49"),
    "sunlit":     ("#ffb480", "#bc6894"),
    "facade":     ("#666891", "#393475"),
    "ridge":      ("#346482", "#212d5b"),
    "forest":     ("#164a60", "#122043"),
    "spruce":     ("#113049", "#0c142e"),
    "tips":       ("#367d79", "#254268"),
    "lake":       ("#68c7cb", "#4565a4"),
    "deep":       ("#21768d", "#142855"),
    "ripple":     ("#b3ebdc", "#739bd3"),
    "glint":      ("#fffac6", "#ffbbab"),
    "wood":       ("#c36b4f", "#633654"),
    "grain":      ("#964755", "#3e2a49"),
    "edge":       ("#ffaf6b", "#c2676e"),
    "light":      ("#fff7cc", "#ffd6a1"),
    "case":       ("#f4cba6", "#b28da3"),
    "bevel":      ("#ce927e", "#775e86"),
    "side":       ("#955e67", "#4d426a"),
    "shadow":     ("#593c55", "#2d2a4b"),
    "leaf":       ("#53b780", "#198785"),
    "bud":        ("#e2ec87", "#70e2bb"),
    "pot":        ("#ff8851", "#df5960"),
}


def render_art():
    scene = Template((SCRIPTS / "workbench.svg.in").read_text(encoding="utf-8"))
    for index, theme in enumerate(("light", "dark")):
        colors = {name: pair[index] for name, pair in COLORS.items()}
        svg = scene.substitute(colors, hide="night" if theme == "light" else "day")
        (OUT / f"workbench-{theme}.svg").write_text(svg, encoding="utf-8")


def latest_release(project):
    request = Request(f"https://api.github.com/repos/maximpri/{project}/releases/latest")
    if token := os.getenv("GITHUB_TOKEN"):
        request.add_header("Authorization", "Bearer " + token)
    with urlopen(request, timeout=30) as response:
        return json.load(response)["tag_name"]


def release_label(tag):
    width = 26 + 8 * len(tag)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="20" role="img">
  <title>{escape(tag)}</title>
  <rect width="{width}" height="20" rx="4" fill="#c3f5dc"/>
  <path fill="#176150" d="M5 5h7v1h1v1h1v1h1v1h1v2h-1v1h-1v1h-1v1h-1v1h-2v-1H9v-1H8v-1H7v-1H6v-1H5Z"/>
  <path fill="#c3f5dc" d="M7 7h2v2H7Z"/>
  <text x="20" y="14" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="12" fill="#0a453e">{escape(tag)}</text>
</svg>
"""


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    render_art()
    for name in ("mlxtop", "declass"):
        label = release_label(latest_release(name))
        (OUT / f"{name}-release.svg").write_text(label, encoding="utf-8")
