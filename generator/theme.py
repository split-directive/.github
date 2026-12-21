AGENT = "#ffb13b"
MASTERMIND = "#4fd6ff"
HACKER = "#5ce08a"
SECURITY = "#ff3b3b"

NAVY = "#0f1724"
SHADOW = "#1b2638"
SUIT = "#3a4456"
MASK = "#e8ecf2"
TEXT = "#c9d2e0"
MUTED = "#8a97ad"

SANS = 'ui-sans-serif, -apple-system, "Segoe UI", Ubuntu, "Helvetica Neue", Arial, sans-serif'
MONO = 'ui-monospace, "JetBrains Mono", "SFMono-Regular", Menlo, Consolas, monospace'


def base_css(height):
    return f"""
    text {{ font-family: {SANS}; }}
    .h1, .kicker, .title, .meta, .more, .tag, .pill, .status, .mono {{ font-family: {MONO}; }}

    .h1 {{ font-size: 22px; font-weight: 700; letter-spacing: 6px; fill: {MASK}; }}
    .kicker {{ font-size: 11px; letter-spacing: 2.5px; fill: {MUTED}; font-weight: 600; }}
    .status {{ font-size: 11px; letter-spacing: 1.5px; fill: {MUTED}; }}
    .title {{ font-size: 15px; font-weight: 700; letter-spacing: 2px; fill: {MASK}; }}
    .meta {{ font-size: 11px; letter-spacing: 1.5px; font-weight: 600; }}
    .role, .body {{ font-size: 13px; fill: {TEXT}; }}
    .label {{ font-size: 13px; fill: {MASK}; font-weight: 500; }}
    .more {{ font-size: 12px; font-weight: 600; letter-spacing: 1px; }}
    .tag {{ font-size: 10px; letter-spacing: 2px; fill: {MUTED}; font-weight: 600; }}
    .pill {{ font-size: 9.5px; letter-spacing: 1px; font-weight: 700; }}

    .card {{ fill: {NAVY}; stroke-opacity: .45; stroke-width: 1.2; }}
    .chip-bg {{ fill: #ffffff; fill-opacity: .045; stroke: #ffffff; stroke-opacity: .08; }}
    .chip-more {{ fill: none; stroke-dasharray: 4 4; stroke-opacity: .7; }}

    .ping {{
      transform-box: fill-box; transform-origin: center;
      animation: ping 2s ease-out infinite;
    }}
    .trace {{ fill: none; stroke-width: 1.2; stroke-linejoin: round; opacity: .18; }}
    .eq {{
      transform-box: fill-box; transform-origin: center;
      animation: eq 1s ease-in-out infinite alternate;
    }}
    .in {{ opacity: 0; animation: in .6s ease-out forwards; }}
    .sweep {{ animation: sweep 6s ease-in-out infinite; }}
    .travel {{
      fill: none; stroke-width: 2; stroke-linecap: round;
      stroke-dasharray: 12 112;
      animation: travel 5s linear infinite;
    }}

    @keyframes ping {{
      0% {{ transform: scale(1); opacity: .9; }}
      100% {{ transform: scale(3.2); opacity: 0; }}
    }}
    @keyframes travel {{ from {{ stroke-dashoffset: 12; }} to {{ stroke-dashoffset: -100; }} }}
    @keyframes eq {{ from {{ transform: scaleY(.25); }} to {{ transform: scaleY(1); }} }}
    @keyframes in {{
      from {{ opacity: 0; transform: translateY(6px); }}
      to {{ opacity: 1; transform: none; }}
    }}
    @keyframes sweep {{
      0% {{ transform: translateY(-140px); }}
      100% {{ transform: translateY({height + 140}px); }}
    }}

    @media (prefers-reduced-motion: reduce) {{
      * {{ animation: none !important; }}
      .in, .lead {{ opacity: 1 !important; }}
      .packet {{ display: none; }}
    }}"""
