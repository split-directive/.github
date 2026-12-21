from icons import TINT, use
from svg import el, group, text
from theme import HACKER, MASK, MUTED


class Stagger:
    def __init__(self, start, step):
        self._next = start
        self._step = step

    def __call__(self, *children):
        delay = self._next
        self._next += self._step

        return group(*children, class_="in", style=f"animation-delay:{delay:.2f}s")


def _delay_style(delay):
    return f"animation-delay:{delay}s" if delay else None


def card(x, y, width, height, accent, rx=16):
    return el("rect", x=x, y=y, width=width, height=height, rx=rx, class_="card", stroke=accent)


def _pill(label, right, center_y):
    width = 8 + 6.6 * len(label)
    x = right - width

    background = el(
        "rect",
        x=x,
        y=center_y - 9,
        width=width,
        height=18,
        rx=9,
        fill=MUTED,
        fill_opacity=".14",
        stroke=MUTED,
        stroke_opacity=".5",
    )
    caption = text(
        label,
        x=x + width / 2,
        y=center_y + 3.5,
        text_anchor="middle",
        class_="pill",
        fill=MASK,
    )

    return background + caption


def chip(x, y, width, tech, stagger, height=38):
    color = TINT[tech.icon]
    center_y = y + height / 2

    parts = [
        el("rect", x=x, y=y, width=width, height=height, rx=10, class_="chip-bg"),
        el("rect", x=x, y=y + 9, width=3, height=height - 18, rx=1.5, fill=color),
        use(tech.icon, x + 14, y + (height - 18) / 2, 18),
        text(tech.label, x=x + 42, y=center_y + 4.5, class_="label"),
    ]

    if tech.tag:
        parts.append(_pill(tech.tag, x + width - 10, center_y))

    return stagger(*parts)


def ping(cx, cy, color=HACKER, r=4, delay=0):
    dot = el("circle", cx=cx, cy=cy, r=r, fill=color)
    ring = el(
        "circle",
        cx=cx,
        cy=cy,
        r=r,
        fill="none",
        stroke=color,
        class_="ping",
        style=_delay_style(delay),
    )

    return dot + ring


def status_badge(right, y, label, color, text_fill=None, css_class="meta"):
    dot_x = right - 8.1 * len(label) - 16
    caption = text(label, x=right, y=y, text_anchor="end", class_=css_class, fill=text_fill)

    return ping(dot_x, y - 4, color) + caption


def section_title(x, y, title, kicker, logo):
    return (
        use(logo, x, y - 22, 26, MASK)
        + text(title, x=x + 38, y=y, class_="h1")
        + text(kicker, x=x + 40, y=y + 20, class_="kicker")
    )


def _bar_style(index, period, phase, origin):
    delay = (index * phase) % period

    return f"animation-duration:{period}s;animation-delay:{delay:.2f}s;transform-origin:{origin}"


def equalizer(x, center_y, heights, *, width, step, fill, period, phase, origin="center"):
    bars = [
        el(
            "rect",
            x=x + i * step,
            y=center_y - h / 2,
            width=width,
            height=h,
            rx=width / 2,
            fill=fill,
            class_="eq",
            style=_bar_style(i, period, phase, origin),
        )
        for i, h in enumerate(heights)
    ]

    return "".join(bars)


def cycle_css(name, count, seconds_each, fade=0.08):
    share = 100 / count
    fade_in = share * fade
    fade_out = share * (1 - fade)

    rule = f".{name} {{ opacity: 0; animation: {name} {count * seconds_each}s infinite; }}"
    keyframes = (
        f"@keyframes {name} {{ "
        f"0% {{ opacity: 0; }} "
        f"{fade_in:.2f}% {{ opacity: 1; }} "
        f"{fade_out:.2f}% {{ opacity: 1; }} "
        f"{share:.2f}% {{ opacity: 0; }} "
        f"100% {{ opacity: 0; }} }}"
    )

    return rule + keyframes


def _boundary(left_span, right_span):
    return (left_span[1] + right_span[0]) / 2


def _hard_stops(spans):
    start, end = spans[0][0], spans[-1][1]
    edges = [start] + [_boundary(a, b) for a, b in zip(spans, spans[1:])] + [end]

    return "".join(
        el("stop", offset=round((x - start) / (end - start), 4), stop_color=color)
        for (_, _, color), left, right in zip(spans, edges, edges[1:])
        for x in (left, right)
    )


def relay_pulse(gradient_id, spans, y):
    gradient = el(
        "linearGradient",
        _hard_stops(spans),
        id=gradient_id,
        gradientUnits="userSpaceOnUse",
        x1=spans[0][0],
        x2=spans[-1][1],
        y1=0,
        y2=0,
    )

    pulse = el(
        "path",
        d=f"M{spans[0][0]} {y} H{spans[-1][1]}",
        pathLength=100,
        class_="travel",
        stroke=f"url(#{gradient_id})",
        filter="url(#glow)",
    )

    return gradient + pulse
