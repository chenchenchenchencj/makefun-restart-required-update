"""make.fun entry: the honest 'Restart Required to Update' popup, one line.

The program reproduces the exact 114-character popup the bounty asks for
and stores it in /output/entry.txt. It is a plain standard-library script:
no network, no clock, no dice, and no environment reads except one testing
hook (ENTRY_OUTPUT), which lets a local run point the output elsewhere.
Unlike the real popup, it never interrupts anyone mid-work.
"""

from pathlib import Path

POPUP_LINE = (
    "Restart now to finish updating. Or click Later, and I'll ask again "
    "in 15 minutes, forever, until one of us breaks."
)
DEFAULT_TARGET = "/output/entry.txt"
TESTING_OVERRIDE = "ENTRY_OUTPUT"


def pick_destination() -> Path:
    """Return where the popup goes: the testing override, or the default."""
    import os

    chosen = os.environ.get(TESTING_OVERRIDE, DEFAULT_TARGET)
    return Path(chosen)


def render_popup() -> str:
    """Return the popup text exactly as the bounty wants it, one line."""
    return POPUP_LINE


def publish_popup() -> Path:
    """Write the popup to disk with no trailing newline; return the path."""
    destination = pick_destination()
    if destination.parent != Path("."):
        destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(render_popup().encode("utf-8"))
    return destination


def confirm_popup(destination: Path) -> None:
    """Read the file back and stop unless it holds exactly the popup."""
    stored = destination.read_bytes()
    wanted = render_popup().encode("utf-8")
    if stored != wanted:
        raise SystemExit("entry file does not match the expected popup")


def main() -> None:
    target = publish_popup()
    confirm_popup(target)


if __name__ == "__main__":
    main()
