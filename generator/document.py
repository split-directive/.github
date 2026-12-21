from icons import symbols
from svg import el, group, text
from theme import SUIT, base_css


def _stops(*stops):
    return "".join(
        el("stop", offset=offset, stop_color=color, stop_opacity=opacity)
        for offset, color, opacity in stops
    )


def _shared_defs(width, height):
    background = el(
        "linearGradient",
        _stops((0, "#0b1220", None), (1, "#0a0e17", None)),
        id="bg",
        x1=0,
        y1=0,
        x2=1,
        y2=1,
    )

    grid = el(
        "pattern",
        el("path", d="M24 0H0V24", fill="none", stroke="#ffffff", stroke_opacity=".035"),
        id="grid",
        width=24,
        height=24,
        patternUnits="userSpaceOnUse",
    )

    scanline = el(
        "linearGradient",
        _stops((0, "#fff", 0), (0.5, "#fff", 0.05), (1, "#fff", 0)),
        id="scan",
        x1=0,
        x2=0,
        y1=0,
        y2=1,
    )

    glow = el(
        "filter",
        el("feGaussianBlur", stdDeviation=2.2, result="b"),
        el("feMerge", el("feMergeNode", in_="b"), el("feMergeNode", in_="SourceGraphic")),
        id="glow",
        filterUnits="userSpaceOnUse",
        x=0,
        y=0,
        width=width,
        height=height,
    )

    frame = el(
        "clipPath",
        el("rect", x=1, y=1, width=width - 2, height=height - 2, rx=20),
        id="frame",
    )

    return background + grid + scanline + glow + frame


def _backdrop(width, height):
    layers = group(
        el("rect", width=width, height=height, fill="url(#bg)"),
        el("rect", width=width, height=height, fill="url(#grid)"),
        el("rect", class_="sweep", x=0, y=0, width=width, height=120, fill="url(#scan)"),
        clip_path="url(#frame)",
    )

    border = el(
        "rect",
        x=1,
        y=1,
        width=width - 2,
        height=height - 2,
        rx=20,
        fill="none",
        stroke=SUIT,
    )

    return layers + border


def document(width, height, title, description, body, css="", defs=""):
    svg = el(
        "svg",
        text(title, tag="title", id="t"),
        text(description, tag="desc", id="d"),
        el("defs", symbols(body), _shared_defs(width, height), defs),
        el("style", base_css(height) + css),
        _backdrop(width, height),
        body,
        xmlns="http://www.w3.org/2000/svg",
        viewBox=f"0 0 {width} {height}",
        width=width,
        height=height,
        role="img",
        aria_labelledby="t d",
    )

    return svg + "\n"
