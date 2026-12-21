import re
from dataclasses import dataclass
from functools import cache
from pathlib import Path

from svg import el
from theme import AGENT, HACKER, MASK, MASTERMIND

ICON_DIR = Path(__file__).parent / "icons"

TINT = {
    "agent": AGENT,
    "blender": "#f5792a",
    "code": MASK,
    "cplusplus": "#659ad2",
    "flag": MASK,
    "gnubash": "#4eaa25",
    "hacker": HACKER,
    "jenkins": "#d33833",
    "mastermind": MASTERMIND,
    "penpot": MASK,
    "python": "#ffd43b",
    "steam": MASK,
    "unrealengine": MASK,
}


@dataclass(frozen=True)
class Icon:
    name: str
    view_box: str
    body: str
    multicolor: bool


def _parse(name, path, multicolor):
    source = path.read_text()
    view_box = re.search(r'viewBox="([^"]+)"', source).group(1)
    body = re.search(r"<svg[^>]*>(.*)</svg>", source, re.S).group(1)

    return Icon(name, view_box, body, multicolor)


@cache
def load(name):
    for folder, multicolor in (("color", True), ("mono", False)):
        path = ICON_DIR / folder / f"{name}.svg"

        if path.exists():
            return _parse(name, path, multicolor)

    raise FileNotFoundError(f"no icon named {name!r} in {ICON_DIR}")


def use(name, x, y, size, color=None):
    href = f"#i-{name}"

    if load(name).multicolor:
        return el("use", href=href, x=x - 1, y=y - 2, width=size + 2, height=size + 4)

    return el("use", href=href, x=x, y=y, width=size, height=size, fill=color or TINT[name])


def _symbol(name):
    icon = load(name)

    return el("symbol", icon.body, id=f"i-{name}", viewBox=icon.view_box)


def symbols(markup):
    names = sorted(set(re.findall(r'href="#i-([\w-]+)"', markup)))

    return "".join(_symbol(name) for name in names)
