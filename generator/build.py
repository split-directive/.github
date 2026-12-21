import xml.etree.ElementTree as ElementTree
from pathlib import Path

from sections import crew, header, roadmap, stack

SECTIONS = (header, crew, roadmap, stack)
ASSETS = Path(__file__).resolve().parent.parent / "profile" / "assets"


def _write(name, svg):
    ElementTree.fromstring(svg)
    (ASSETS / name).write_text(svg)

    print(f"profile/assets/{name}  {len(svg):,} bytes")


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)

    for section in SECTIONS:
        for name, svg in section.render().items():
            _write(name, svg)


if __name__ == "__main__":
    main()
