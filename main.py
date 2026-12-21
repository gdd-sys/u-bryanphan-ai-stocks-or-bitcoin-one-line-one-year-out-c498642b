"""AI Stocks or Bitcoin: One Line, One Year Out.

The entry
---------
    Bitcoin beats AI stocks over the next 12 months: AI must burn billions
    on chips and power to stand still, while Bitcoin's 21-million cap never
    sends an invoice.

Why this line, and why it is built in this order
-------------------------------------------------
The brief asks for ONE sharp line (max 180 characters) that commits to
whether AI stocks or Bitcoin outperform over the next 12 months, and says
why. Pairs are judged on a clear call first, then conviction, clarity,
memorable phrasing, and tight English. Every choice below serves those
criteria in that order.

1. The call is the first three words ("Bitcoin beats AI stocks").
   Both sides are named, the winner is unambiguous, and "over the next
   12 months" pins the horizon the brief asks for. A judge scanning a
   pair knows the position before the colon; nothing hedges it later.

2. The reason is a cost asymmetry, not a price guess.
   AI's growth is not free: staying competitive means continuously
   buying scarce chips and the electricity to run them. "Burn billions
   ... to stand still" is the reversal at the centre of the line -- the
   most dynamic industry on earth is on a treadmill where enormous
   spending merely defends its position against rivals doing the same.

3. Bitcoin's side needs no spending at all.
   The "21-million cap" is the specific, checkable detail: supply is
   fixed by protocol, so scarcity does not have to be purchased,
   defended, or renewed each quarter. Where AI must keep paying to
   stand still, Bitcoin's constraint holds by itself.

4. The punchline is an invoice that never arrives.
   "Never sends an invoice" converts the abstract supply cap into a
   concrete image and mirrors the first half exactly: billions burned
   on one side, no bill at all on the other. It lands as the final
   words, so the asymmetry is what the reader carries away.

Validation
----------
``validate_entry`` checks the competition constraints (exactly one line,
at most 180 characters), verifies the argument beats appear in order
(call -> horizon -> AI's treadmill -> fixed cap -> punchline), and
rejects hedging language so the entry can never drift into a both-sides
non-call. ``write_entry`` writes the line to ``/output/entry.txt`` by
default and reads it back to prove what landed on disk is exactly the
entry.
"""

from pathlib import Path

# The entry: one line, 160 characters, clear call first, punchline last.
ENTRY = (
    "Bitcoin beats AI stocks over the next 12 months: AI must burn "
    "billions on chips and power to stand still, while Bitcoin's "
    "21-million cap never sends an invoice."
)

MAX_CHARS = 180

# The argument beats, in the order they must appear (see module
# docstring): the call naming both sides, the horizon, AI's spending
# treadmill, Bitcoin's fixed cap, and the invoice punchline.
BEATS = (
    "bitcoin beats ai stocks",
    "next 12 months",
    "burn billions on chips and power to stand still",
    "21-million cap",
    "never sends an invoice",
)

# Hedging and both-sides phrases this entry deliberately avoids: the
# brief rewards conviction and punishes a hedged non-call.
BANNED_HEDGES = (
    "maybe",
    "might",
    "could go either way",
    "on the other hand",
    "both will",
    "it depends",
    "hard to say",
    "only time will tell",
    "diversify",
)


def validate_entry(entry: str = ENTRY) -> str:
    """Validate *entry* against the brief; return it unchanged if it passes.

    Checks, in order:
    - it is a non-empty string with no leading/trailing whitespace;
    - it is exactly one line (no newline or carriage return anywhere);
    - it is at most MAX_CHARS (180) characters;
    - all five argument beats are present, in order, case-insensitively;
    - it contains none of the banned hedging phrases.

    Raises ValueError with a specific reason on the first failure.
    """
    if not isinstance(entry, str) or not entry:
        raise ValueError("entry must be a non-empty string")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters; limit is {MAX_CHARS}"
        )

    lowered = entry.lower()
    cursor = 0
    for beat in BEATS:
        found = lowered.find(beat, cursor)
        if found == -1:
            raise ValueError(
                f"argument beat missing or out of order: {beat!r} "
                f"(expected beats in order: {BEATS!r})"
            )
        cursor = found + len(beat)

    for phrase in BANNED_HEDGES:
        if phrase in lowered:
            raise ValueError(f"entry hedges with banned phrase: {phrase!r}")

    return entry


def audit_call(entry: str = ENTRY) -> dict:
    """Audit the conviction mechanics beyond the format checks.

    The call only lands if three mechanics hold at once, so each is
    measured rather than assumed:

    - exactly one winner is named: "bitcoin beats" appears once and the
      reverse claim never appears, so the line cannot be read as a
      both-sides hedge;
    - the cost asymmetry is concrete on both sides: a spending verb
      with a scale ("burn billions") and two named inputs ("chips",
      "power") against a numbered cap ("21-million");
    - the punchline is the final image, so the invoice that never
      arrives is the last thing read, with nothing after it to dilute
      the asymmetry.

    Returns the measured positions so a future edit can see how much
    headroom each mechanic has.
    """
    lowered = entry.lower()
    wins = lowered.count("bitcoin beats ai stocks")
    if wins != 1:
        raise ValueError(f"expected exactly one clear call, found {wins}")
    if "ai stocks beat bitcoin" in lowered or "ai stocks beats" in lowered:
        raise ValueError("entry also claims the reverse winner")
    for detail in ("burn billions", "chips", "power", "21-million"):
        if detail not in lowered:
            raise ValueError(f"concrete detail missing: {detail!r}")
    words = [word.strip(".,:;!?") for word in lowered.split()]
    if words[-4:] != ["never", "sends", "an", "invoice"]:
        raise ValueError("punchline 'never sends an invoice' must end the line")
    if len(words) > 32:
        raise ValueError(f"line is {len(words)} words; the call should stay tight")
    return {
        "call_at": lowered.index("bitcoin beats ai stocks"),
        "treadmill_at": lowered.index("to stand still"),
        "cap_at": lowered.index("21-million cap"),
        "words": len(words),
        "headroom_chars": MAX_CHARS - len(entry),
    }


def run_negative_tests() -> int:
    """Feed mutated entries to the validator; every one must be rejected.

    Covers each failure mode the brief cares about: over the character
    limit, split across lines, hedged, missing one side of the call,
    argument beats out of order, and padded with stray whitespace.
    Returns the number of mutations correctly rejected; raises
    AssertionError if any mutation slips through.
    """
    mutations = {
        "too long": ENTRY + " " + "x" * (MAX_CHARS - len(ENTRY) + 1),
        "multi-line": ENTRY.replace(": AI", ":\nAI"),
        "hedged": ENTRY.replace("Bitcoin beats", "Maybe Bitcoin beats"),
        "missing side": ENTRY.replace("AI stocks", "stocks"),
        "beats out of order": (
            "Bitcoin's 21-million cap never sends an invoice, so Bitcoin "
            "beats AI stocks over the next 12 months while AI must burn "
            "billions on chips and power to stand still."
        ),
        "stray whitespace": " " + ENTRY,
        "empty": "",
    }
    for name, mutated in mutations.items():
        try:
            validate_entry(mutated)
        except ValueError:
            continue
        raise AssertionError(f"negative test slipped through: {name}")
    return len(mutations)


def write_entry(path: str | Path = "/output/entry.txt") -> Path:
    """Validate the entry, write it to *path*, and verify by reading back.

    Creates parent directories as needed. The file contains the entry
    followed by a single trailing newline. Raises ValueError if the
    read-back content does not match the entry exactly.
    """
    validate_entry(ENTRY)
    audit_call(ENTRY)
    run_negative_tests()
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")

    read_back = target.read_text(encoding="utf-8")
    if read_back != ENTRY + "\n":
        raise ValueError(
            f"read-back mismatch for {target}: {read_back!r} != {ENTRY!r}"
        )
    validate_entry(read_back.rstrip("\n"))
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"{ENTRY}")
    print(f"({len(ENTRY)} characters, written to {written})")
