from components import Stagger, ping, relay_pulse, section_title
from content import ROADMAP_KICKER, ROADMAP_TITLE, STAGES
from document import document
from svg import el, text
from theme import MUTED, NAVY, SUIT

WIDTH, HEIGHT = 900, 232
LINE_Y, LINE_LEFT, LINE_RIGHT = 152, 84, 816
LINE_LENGTH = LINE_RIGHT - LINE_LEFT
BRACKET_Y, BRACKET_REACH = 108, 32
PHASE_COUNT = sum(len(stage.phases) for stage in STAGES)
STEP = LINE_LENGTH / (PHASE_COUNT - 1)

CSS = f".upcoming .label {{ fill: {MUTED}; }}"


def _numbered():
    number = 1

    for stage in STAGES:
        for phase in stage.phases:
            yield number, phase, stage
            number += 1


def _spans():
    first = 1

    for stage in STAGES:
        last = first + len(stage.phases) - 1
        yield stage, first, last
        first = last + 1


def _x(number):
    return LINE_LEFT + (number - 1) * STEP


def _node(phase, x, accent):
    if phase.state == "now":
        return ping(x, LINE_Y, accent, r=7)

    if phase.state == "done":
        return el("circle", cx=x, cy=LINE_Y, r=7, fill=accent)

    return el("circle", cx=x, cy=LINE_Y, r=6, fill=NAVY, stroke=accent, stroke_width=2)


def _phase(number, phase, stage, stagger):
    x = _x(number)
    index = text(f"{number:02d}", x=x, y=LINE_Y - 18, text_anchor="middle", class_="meta")

    label = "".join(
        text(line, x=x, y=LINE_Y + 30 + i * 16, text_anchor="middle", class_="label")
        for i, line in enumerate(phase.label)
    )

    return stagger(
        el("g", index, fill=stage.accent),
        _node(phase, x, stage.accent),
        el("g", label, class_="upcoming" if phase.state == "next" else None),
    )


def _bracket(stage, first, last):
    left, right = _x(first) - BRACKET_REACH, _x(last) + BRACKET_REACH

    line = el(
        "path",
        d=f"M{left} {BRACKET_Y + 6} V{BRACKET_Y} H{right} V{BRACKET_Y + 6}",
        fill="none",
        stroke=stage.accent,
        stroke_opacity=".6",
    )

    title = text(
        stage.title,
        x=(left + right) / 2,
        y=BRACKET_Y - 8,
        text_anchor="middle",
        class_="meta",
        fill=stage.accent,
    )

    trace = el("path", d=f"M{_x(first)} {LINE_Y} H{_x(last)}", class_="trace", stroke=stage.accent)

    return line + title + trace


def _stage_span(stage, first, last):
    left = LINE_LEFT if first == 1 else _x(first) - STEP / 2
    right = LINE_RIGHT if last == PHASE_COUNT else _x(last) + STEP / 2

    return left, right, stage.accent


def _track():
    base = el("path", d=f"M{LINE_LEFT} {LINE_Y} H{LINE_RIGHT}", stroke=SUIT, stroke_width=1.2)
    brackets = "".join(_bracket(*span) for span in _spans())

    pulse = relay_pulse("stage-pulse", [_stage_span(*span) for span in _spans()], LINE_Y)

    return base + brackets + pulse


def _describe(stage):
    phases = ", ".join(f"{' '.join(phase.label)} ({phase.state})" for phase in stage.phases)

    return f"{stage.title.capitalize()}: {phases}."


def _description():
    stages = " ".join(_describe(stage) for stage in STAGES)

    return f"Roadmap in nine phases and three stages. {stages}"


def render():
    stagger = Stagger(0.1, 0.08)

    title = section_title(40, 52, ROADMAP_TITLE, ROADMAP_KICKER, "flag")
    phases = "".join(_phase(*entry, stagger) for entry in _numbered())

    body = title + _track() + phases
    svg = document(WIDTH, HEIGHT, ROADMAP_TITLE.title(), _description(), body, CSS)

    return {"roadmap.svg": svg}
