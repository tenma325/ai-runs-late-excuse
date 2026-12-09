"""An assistant that was late because its alarm held a meeting.

Written for the make.fun bounty called One Line, One
Excuse: The AI Runs Late, this program outputs a single
short line in the voice of an AI assistant explaining
itself to an employer. The joke borrows the assistant's
own workplace vocabulary: the alarm clock becomes a
colleague, the snooze button becomes a management style,
and the apology itself gets scheduled, deferred and
minuted like any other agenda item that overruns. The
excuse works because the assistant sounds sincere while
describing a morning nobody could possibly defend.
"""

from pathlib import Path

ENTRY = "Sorry I'm late — my morning stand-up with the alarm clock ran long because it kept snoozing my apologies and asking for a follow-up meeting."


def workplace_props_present(text: str) -> list[str]:
    """Collect the office props the excuse leans on, in order.

    The humour depends on corporate furniture appearing in
    a bedroom scene, so this helper walks the line and
    gathers each workplace term as it arrives, returning
    them in reading order for the caller to verify that
    the stand-up, the snoozing and the follow-up meeting
    all made it into the final excuse intact.
    """
    markers = ["stand-up", "alarm clock", "snoozing", "follow-up meeting"]
    found: list[str] = []
    cursor = 0
    lowered = text.lower()
    for marker in markers:
        position = lowered.find(marker, cursor)
        if position != -1:
            found.append(marker)
            cursor = position + len(marker)
    return found


def excuse_opens_with_apology(text: str) -> bool:
    """Confirm the line apologises before it explains.

    An excuse that starts with the explanation sounds like
    a defence, so this helper checks the very first word
    is the apology itself and that the lateness is owned
    in the opening clause, before any alarm clock gets
    blamed for anything that happened that morning.
    """
    return text.startswith("Sorry I'm late")


def line_shape_is_single(text: str) -> bool:
    """Check the excuse stays a single short spoken line.

    It must contain no line break, end with one full stop,
    and stay comfortably short enough to be said out loud
    in one breath by a flustered assistant at the office
    door, which is exactly the scene the bounty describes.
    """
    stripped = text.strip()
    return "\n" not in stripped and stripped.endswith(".") and len(stripped) <= 200


def main() -> None:
    props = workplace_props_present(ENTRY)
    assert props == ["stand-up", "alarm clock", "snoozing", "follow-up meeting"], props
    assert excuse_opens_with_apology(ENTRY), "apology must come before any explanation"
    assert line_shape_is_single(ENTRY), "one short line only"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
