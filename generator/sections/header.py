from math import dist

from components import card, cycle_css, ping, relay_pulse, status_badge
from content import CREW, FEED_TITLE, INTRO, KICKER, NAME, TAGLINES
from document import document
from icons import use
from svg import el, group, text
from theme import AGENT, HACKER, MASK, MASTERMIND, MUTED, SECURITY

WIDTH, HEIGHT = 900, 300
RULE_LEFT, RULE_RIGHT, RULE_Y = 40, 420, 262

TAGLINE_SECONDS = 4.0
TYPING_SECONDS = len(TAGLINES) * TAGLINE_SECONDS
TYPED_AT = 100 / len(TAGLINES) * 0.35

WINDOW_X, WINDOW_Y, WINDOW_WIDTH, WINDOW_HEIGHT = 440, 30, 424, 242

HEIST_SECONDS = 12.0
WALL = "#5b6b80"
WALLS = (
    "M458 80 H846 V200 M846 230 V256 H510 M480 256 H458 V80",
    "M596 80 V150 M596 180 V256",
    "M726 80 V200 M726 230 V256",
)
ROOMS = (("LOBBY", 466), ("HALL", 604), ("VAULT", 734))
DOORS = (("2A", 596, 150, "door-a"), ("2B", 726, 200, "door-b"))
LASER_XS = (636, 661, 686)
LOOT = (800, 215)
CAMERA = (838, 88)

ROUTE = (
    (0.0, (495, 262)),
    (1.6, (495, 165)),
    (2.4, (580, 165)),
    (3.0, (580, 165)),
    (3.4, (612, 165)),
    (3.8, (612, 165)),
    (5.0, (712, 165)),
    (5.5, (712, 215)),
    (5.8, (712, 215)),
    (6.8, LOOT),
    (7.4, LOOT),
    (8.2, (858, 215)),
    (HEIST_SECONDS, (858, 215)),
)


def _percent(seconds):
    return f"{seconds / HEIST_SECONDS * 100:.1f}%"


def _toggle(name, prop, before, after, start, end):
    return (
        f"@keyframes {name} {{ "
        f"0%, {_percent(start - 0.01)} {{ {prop}: {before}; }} "
        f"{_percent(start)}, {_percent(end - 0.01)} {{ {prop}: {after}; }} "
        f"{_percent(end)}, 100% {{ {prop}: {before}; }} }}"
    )


CSS = f"""
    .name {{ font-size: 38px; font-weight: 800; letter-spacing: -.5px; }}
    .tagline {{ font-size: 17px; font-weight: 600; fill: {MASK}; }}
    .room {{ font-size: 9.5px; letter-spacing: 2px; fill: {MUTED}; opacity: .7; }}
    .door-id {{ font-size: 9.5px; fill: {MUTED}; }}
    .rule {{ fill: none; stroke-width: 1.5; opacity: .5; }}

    .type {{
      transform-box: fill-box; transform-origin: left;
      animation: type {TYPING_SECONDS}s steps(30) infinite;
    }}
    .door, .laser, .loot {{
      animation-duration: {HEIST_SECONDS}s;
      animation-iteration-count: infinite;
    }}
    .door-a {{ fill: {SECURITY}; animation-name: door-a; }}
    .door-b {{ fill: {SECURITY}; animation-name: door-b; }}
    .laser {{ animation-name: laser; }}
    .loot {{ animation-name: loot; }}
    .cam {{
      transform-origin: {CAMERA[0]}px {CAMERA[1]}px;
      animation: cam 3.5s ease-in-out infinite alternate;
    }}

    @keyframes type {{
      0% {{ transform: scaleX(0); }}
      {TYPED_AT:.1f}% {{ transform: scaleX(1); }}
      100% {{ transform: scaleX(1); }}
    }}
    @keyframes cam {{ from {{ transform: rotate(-14deg); }} to {{ transform: rotate(16deg); }} }}
    {_toggle("door-a", "fill", SECURITY, HACKER, 2.8, 11.4)}
    {_toggle("door-b", "fill", SECURITY, HACKER, 5.6, 11.4)}
    {_toggle("laser", "opacity", 1, 0.06, 3.6, 6.0)}
    {_toggle("loot", "opacity", 1, 0, 6.8, 11.5)}

    {cycle_css("tagline-slot", len(TAGLINES), TAGLINE_SECONDS)}"""


def _delay(index, seconds):
    return f"animation-delay:{index * seconds}s"


def _typing_clip(index):
    reveal = el(
        "rect",
        class_="type",
        style=_delay(index, TAGLINE_SECONDS),
        x=64,
        y=118,
        width=360,
        height=30,
    )

    return el("clipPath", reveal, id=f"type-{index}")


def _typing_clips():
    return "".join(_typing_clip(i) for i in range(len(TAGLINES)))


def _tagline(index, line):
    typed = text(line, x=64, y=139, class_="tagline mono", clip_path=f"url(#type-{index})")
    slot = "tagline-slot lead" if index == 0 else "tagline-slot"

    return group(typed, class_=slot, style=_delay(index, TAGLINE_SECONDS))


def _intro():
    greeting = [
        text(KICKER, x=40, y=52, class_="kicker"),
        text(NAME, x=38, y=100, class_="name", fill=MASK),
        text("$", x=40, y=139, class_="mono", font_size=17, fill=HACKER),
    ]

    taglines = [_tagline(i, line) for i, line in enumerate(TAGLINES)]

    paragraph = [
        text(line, x=40, y=190 + i * 21, class_="body", font_size=14.5)
        for i, line in enumerate(INTRO)
    ]

    return "".join(greeting + taglines + paragraph) + _split_rule()


def _split_rule():
    width = (RULE_RIGHT - RULE_LEFT) / len(CREW)
    spans = [
        (RULE_LEFT + i * width, RULE_LEFT + (i + 1) * width, role.accent)
        for i, role in enumerate(CREW)
    ]

    line = el("path", d=f"M{RULE_LEFT} {RULE_Y} H{RULE_RIGHT}", class_="rule", stroke="url(#crew)")

    return relay_pulse("crew", spans, RULE_Y) + line


def _feed_chrome():
    frame = card(WINDOW_X, WINDOW_Y, WINDOW_WIDTH, WINDOW_HEIGHT, MASTERMIND, rx=14)

    divider = el(
        "path",
        d=f"M{WINDOW_X} {WINDOW_Y + 34} h{WINDOW_WIDTH}",
        stroke="#ffffff",
        stroke_opacity=".07",
    )

    title = text(FEED_TITLE, x=WINDOW_X + 18, y=WINDOW_Y + 21, class_="meta", fill=MUTED)
    live = status_badge(WINDOW_X + WINDOW_WIDTH - 18, WINDOW_Y + 21, "LIVE", SECURITY, SECURITY)

    return frame + divider + title + live


def _floor_plan():
    walls = "".join(
        el("path", d=d, fill="none", stroke=WALL, stroke_width=2.5, stroke_linecap="square")
        for d in WALLS
    )

    rooms = "".join(text(name, x=x, y=96, class_="room mono") for name, x in ROOMS)

    doors = "".join(
        el("rect", x=x - 2, y=y, width=4, height=30, rx=1, class_=f"door {css_class}")
        + text(label, x=x + 6, y=y - 4, class_="door-id mono")
        for label, x, y, css_class in DOORS
    )

    return walls + rooms + doors


def _lasers():
    beams = "".join(
        el("path", d=f"M{x} 84 V252", stroke=SECURITY, stroke_width=1.5, filter="url(#glow)")
        + el("circle", cx=x, cy=84, r=2, fill=SECURITY)
        + el("circle", cx=x, cy=252, r=2, fill=SECURITY)
        for x in LASER_XS
    )

    return group(beams, class_="laser")


def _camera():
    x, y = CAMERA
    cone = el("path", d=f"M{x} {y} L778 156 L812 166 Z", fill=SECURITY, fill_opacity=".12")
    lens = el("rect", x=x - 5, y=y - 3, width=10, height=6, rx=2, fill=SECURITY)

    return group(cone, lens, class_="cam")


def _loot():
    x, y = LOOT
    diamond = el("path", d=f"M{x} {y - 8} L{x + 8} {y} L{x} {y + 8} L{x - 8} {y} Z", fill=MASK)

    return group(diamond, ping(x, y, MASK, r=5), class_="loot")


def _route_path():
    points = [ROUTE[0][1]]

    for _, point in ROUTE[1:]:
        if point != points[-1]:
            points.append(point)

    return "M" + " L".join(f"{x} {y}" for x, y in points)


def _key_points():
    travelled = [0.0]

    for (_, previous), (_, point) in zip(ROUTE, ROUTE[1:]):
        travelled.append(travelled[-1] + dist(previous, point))

    return ";".join(f"{length / travelled[-1]:.4f}" for length in travelled)


def _key_times():
    return ";".join(f"{seconds / HEIST_SECONDS:.4f}" for seconds, _ in ROUTE)


def _agent():
    motion = el(
        "animateMotion",
        path=_route_path(),
        keyPoints=_key_points(),
        keyTimes=_key_times(),
        calcMode="linear",
        dur=f"{HEIST_SECONDS}s",
        repeatCount="indefinite",
    )

    fade = el(
        "animate",
        attributeName="opacity",
        values="1;1;0;0",
        keyTimes="0;0.69;0.7;1",
        dur=f"{HEIST_SECONDS}s",
        repeatCount="indefinite",
    )

    body = el("circle", r=5, fill=AGENT)
    halo = el("circle", r=10, fill=AGENT, fill_opacity=".15")

    return group(halo, body, motion, fade, class_="packet")


def _drone():
    orbit = el(
        "animateMotion",
        path="M640 132 a40 28 0 1 0 80 0 a40 28 0 1 0 -80 0",
        dur="7s",
        repeatCount="indefinite",
    )

    vision = el(
        "circle",
        r=22,
        fill=MASTERMIND,
        fill_opacity=".06",
        stroke=MASTERMIND,
        stroke_opacity=".45",
        stroke_dasharray="3 4",
    )

    return group(vision, use("mastermind", -8, -8, 16), orbit, class_="packet")


def _feed():
    return _feed_chrome() + _floor_plan() + _lasers() + _camera() + _loot() + _agent() + _drone()


def _description():
    return (
        f"{' '.join(INTRO)} "
        "An animated floor plan shows the heist: the Field Agent walks in, the Hacker opens "
        "the doors and switches the lasers off, the Mastermind's drone watches, "
        "and the loot is carried out."
    )


def render():
    body = _intro() + _feed()
    svg = document(WIDTH, HEIGHT, NAME.title(), _description(), body, CSS, _typing_clips())

    return {"header.svg": svg}
