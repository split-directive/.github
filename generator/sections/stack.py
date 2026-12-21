from components import Stagger, card, chip, section_title
from content import STACK, STACK_KICKER, STACK_TITLE
from document import document
from svg import el, text

WIDTH, HEIGHT = 900, 314
PANEL_GAP, PANEL_TOP = 14, 92
PANEL_WIDTH = (WIDTH - 80 - (len(STACK) - 1) * PANEL_GAP) / len(STACK)
PANEL_HEIGHT = 194


def _panel(column, x, stagger):
    frame = card(x, PANEL_TOP, PANEL_WIDTH, PANEL_HEIGHT, column.accent)
    accent = el("rect", x=x + 18, y=PANEL_TOP + 18, width=18, height=3, rx=1.5, fill=column.accent)
    title = text(column.title, x=x + 18, y=PANEL_TOP + 42, class_="meta", fill=column.accent)

    chips = "".join(
        chip(x + 14, PANEL_TOP + 60 + row * 44, PANEL_WIDTH - 28, tech, stagger)
        for row, tech in enumerate(column.items)
    )

    return frame + accent + title + chips


def _describe_tech(tech):
    return f"{tech.label} ({tech.tag.lower()})" if tech.tag else tech.label


def _describe(column):
    items = ", ".join(_describe_tech(tech) for tech in column.items)

    return f"{column.title.title()}: {items}."


def _description():
    return " ".join(_describe(column) for column in STACK)


def render():
    stagger = Stagger(0.1, 0.05)

    title = section_title(40, 52, STACK_TITLE, STACK_KICKER, "code")
    panels = "".join(
        _panel(column, 40 + i * (PANEL_WIDTH + PANEL_GAP), stagger)
        for i, column in enumerate(STACK)
    )

    svg = document(WIDTH, HEIGHT, STACK_TITLE.title(), _description(), title + panels)

    return {"stack.svg": svg}
