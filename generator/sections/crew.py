from components import Stagger, card, equalizer, ping, section_title
from content import CREW, CREW_KICKER, CREW_TITLE
from document import document
from icons import use
from svg import el, group, text, tspan
from theme import AGENT, HACKER, MASK, MUTED, SECURITY

WIDTH, HEIGHT = 900, 340
CARD_TOP, CARD_HEIGHT, CARD_GAP = 92, 220, 16
CARD_WIDTH = (WIDTH - 80 - 2 * CARD_GAP) / 3
DEMO_TOP, DEMO_HEIGHT = CARD_TOP + 150, 52
DEMO_SECONDS = 5

PIN_COUNT = 5
HACK_COMMAND = "unlock door 2B"

CSS = f"""
    .demo {{ font-size: 12px; }}
    .pin {{ fill: {MUTED}; animation: pin {DEMO_SECONDS}s ease-in-out infinite; }}
    .typed {{
      transform-box: fill-box; transform-origin: left;
      animation: typed {DEMO_SECONDS}s steps({len(HACK_COMMAND)}) infinite;
    }}
    .reply {{ opacity: 0; animation: reply {DEMO_SECONDS}s infinite; }}
    .radar {{ animation: radar 3s linear infinite; }}

    @keyframes pin {{
      0%, 8% {{ transform: none; fill: {MUTED}; }}
      18%, 78% {{ transform: translateY(-7px); fill: {AGENT}; }}
      90%, 100% {{ transform: none; fill: {MUTED}; }}
    }}
    @keyframes typed {{
      0% {{ transform: scaleX(0); }}
      40%, 100% {{ transform: scaleX(1); }}
    }}
    @keyframes reply {{
      0%, 44% {{ opacity: 0; }}
      50%, 92% {{ opacity: 1; }}
      100% {{ opacity: 0; }}
    }}
    @keyframes radar {{ to {{ transform: rotate(360deg); }} }}"""


def _caption(x, center_y, label, fill=MUTED):
    return text(label, x=x, y=center_y + 4, text_anchor="end", class_="mono demo", fill=fill)


def _lock_demo(x, right, center_y, accent):
    pins = "".join(
        el(
            "rect",
            x=x + 16 + i * 14,
            y=center_y - 4,
            width=8,
            height=14,
            rx=2,
            class_="pin",
            style=f"animation-delay:{i * 0.35:.2f}s",
        )
        for i in range(PIN_COUNT)
    )

    cylinder = el("path", d=f"M{x + 10} {center_y + 13} h{PIN_COUNT * 14 + 8}", stroke=accent)

    return pins + cylinder + _caption(right, center_y, "picking lock 2A")


def _hack_demo(x, right, center_y, accent):
    clip_id = "hack-typed"
    reveal = el(
        "rect",
        x=x + 28,
        y=center_y - 10,
        width=8 * len(HACK_COMMAND),
        height=20,
        class_="typed",
    )

    command = el(
        "text",
        tspan(HACK_COMMAND, fill=MASK),
        x=x + 28,
        y=center_y + 4,
        class_="mono demo",
        clip_path=f"url(#{clip_id})",
    )

    return (
        el("clipPath", reveal, id=clip_id)
        + text("$", x=x + 14, y=center_y + 4, class_="mono demo", fill=accent)
        + command
        + group(_caption(right, center_y, "✓ open · 5s", HACKER), class_="reply")
    )


def _radar_demo(x, right, center_y, accent):
    cx, cy, r = x + 38, center_y, 19

    rings = "".join(
        el("circle", cx=cx, cy=cy, r=radius, fill="none", stroke=accent, stroke_opacity=".35")
        for radius in (r, r / 2)
    )

    sweep = el(
        "path",
        d=f"M{cx} {cy} L{cx + r} {cy} A{r} {r} 0 0 0 {cx + r * 0.71} {cy - r * 0.71} Z",
        fill=accent,
        fill_opacity=".35",
        class_="radar",
        style=f"transform-origin:{cx}px {cy}px",
    )

    blips = "".join(
        ping(cx + dx, cy + dy, SECURITY, r=2, delay=delay)
        for dx, dy, delay in ((9, -8, 0), (-11, 5, 0.7), (4, 12, 1.4))
    )

    return rings + sweep + blips + _caption(right, center_y, "3 lasers · 1 camera")


DEMOS = {"agent": _lock_demo, "hacker": _hack_demo, "mastermind": _radar_demo}


def _demo(role, x):
    left, right = x + 16, x + CARD_WIDTH - 30
    center_y = DEMO_TOP + DEMO_HEIGHT / 2

    panel = el(
        "rect",
        x=left,
        y=DEMO_TOP,
        width=CARD_WIDTH - 32,
        height=DEMO_HEIGHT,
        rx=10,
        class_="chip-bg",
    )

    return panel + DEMOS[role.icon](left, right, center_y, role.accent)


def _voice(role, x, index):
    return equalizer(
        x + CARD_WIDTH - 44,
        CARD_TOP + 36,
        (6, 13, 9, 15),
        width=3,
        step=6,
        fill=role.accent,
        period=0.45 + index * 0.1,
        phase=0.13,
    )


def _card(role, index, stagger):
    x = 40 + index * (CARD_WIDTH + CARD_GAP)

    heading = [
        card(x, CARD_TOP, CARD_WIDTH, CARD_HEIGHT, role.accent),
        use(role.icon, x + 20, CARD_TOP + 22, 26),
        text(role.title, x=x + 58, y=CARD_TOP + 36, class_="title"),
        text(role.job, x=x + 58, y=CARD_TOP + 54, class_="meta", fill=role.accent),
        _voice(role, x, index),
    ]

    description = [
        text(line, x=x + 20, y=CARD_TOP + 88 + i * 19, class_="body")
        for i, line in enumerate(role.description)
    ]

    return stagger(*heading, *description, _demo(role, x))


def _description():
    roles = " ".join(
        f"{role.title.title()} ({role.job.lower()}): {' '.join(role.description)}" for role in CREW
    )

    return f"Three roles, one plan. {roles}"


def render():
    stagger = Stagger(0.1, 0.15)

    title = section_title(40, 52, CREW_TITLE, CREW_KICKER, "agent")
    cards = "".join(_card(role, i, stagger) for i, role in enumerate(CREW))

    svg = document(WIDTH, HEIGHT, CREW_TITLE.title(), _description(), title + cards, CSS)

    return {"crew.svg": svg}
