from dataclasses import dataclass

from theme import AGENT, HACKER, MASTERMIND


@dataclass(frozen=True)
class Tech:
    icon: str
    label: str
    tag: str | None = None


@dataclass(frozen=True)
class Role:
    icon: str
    title: str
    job: str
    accent: str
    description: tuple[str, ...]


@dataclass(frozen=True)
class Phase:
    label: tuple[str, ...]
    state: str = "next"


@dataclass(frozen=True)
class Stage:
    title: str
    accent: str
    phases: tuple[Phase, ...]


@dataclass(frozen=True)
class Column:
    title: str
    accent: str
    items: tuple[Tech, ...]


NAME = "SPLIT DIRECTIVE"
KICKER = "> co-op heist · 3 players · pre-alpha"

TAGLINES = (
    "three players. one heist.",
    "nobody can finish alone.",
    "the crew wins by talking.",
    "lasers. sensors. locked doors.",
)

INTRO = (
    "A cooperative heist game for three players,",
    "where each one sees only part of the problem.",
    "Built in Unreal Engine 5, coming to Steam.",
)

FEED_TITLE = "SECURITY FEED · FLOOR 2"

CREW_TITLE = "THE CREW"
CREW_KICKER = "THREE ROLES · ONE PLAN · NOBODY FINISHES ALONE"

CREW = (
    Role(
        icon="agent",
        title="FIELD AGENT",
        job="THE HANDS",
        accent=AGENT,
        description=(
            "Walks in, picks locks and finds",
            "clues. Takes the loot and carries",
            "it out.",
        ),
    ),
    Role(
        icon="hacker",
        title="HACKER",
        job="THE SYSTEMS",
        accent=HACKER,
        description=(
            "Walks in with a laptop. Unlocks",
            "doors and switches security off",
            "for a few seconds.",
        ),
    ),
    Role(
        icon="mastermind",
        title="MASTERMIND",
        job="THE EYES & THE PLAN",
        accent=MASTERMIND,
        description=(
            "Flies a drone that sees the",
            "security. Holds the map, every ID",
            "and the plan.",
        ),
    ),
)

ROADMAP_TITLE = "ROADMAP"
ROADMAP_KICKER = "THREE STAGES · NINE PHASES · EACH ENDS ON A TEST"

STAGES = (
    Stage(
        title="MAKE IT WORK",
        accent=AGENT,
        phases=(
            Phase(("Lobby", "system"), "now"),
            Phase(("Blender", "assets"), "now"),
            Phase(("First", "playable")),
        ),
    ),
    Stage(
        title="MAKE IT FUN",
        accent=HACKER,
        phases=(
            Phase(("Art &", "style")),
            Phase(("Find", "the fun")),
            Phase(("Closed", "beta")),
        ),
    ),
    Stage(
        title="ITERATE & IMPROVE",
        accent=MASTERMIND,
        phases=(
            Phase(("Public", "alpha")),
            Phase(("Feedback &", "improve")),
            Phase(("Public", "launch")),
        ),
    ),
)

STACK_TITLE = "BUILT WITH"
STACK_KICKER = "C++ ONLY · PEER-TO-PEER · ASSETS FROM SCRIPTS"

STACK = (
    Column(
        title="ENGINE",
        accent=MASTERMIND,
        items=(
            Tech("unrealengine", "Unreal Engine 5"),
            Tech("cplusplus", "C++", "NO BLUEPRINTS"),
            Tech("steam", "Steam lobbies"),
        ),
    ),
    Column(
        title="ASSETS & DESIGN",
        accent=AGENT,
        items=(
            Tech("blender", "Blender"),
            Tech("python", "Python", "BUILD SCRIPTS"),
            Tech("penpot", "Penpot"),
        ),
    ),
    Column(
        title="TOOLING",
        accent=HACKER,
        items=(
            Tech("jenkins", "Jenkins"),
            Tech("gnubash", "Bash"),
            Tech("code", "Automation tests"),
        ),
    ),
)
