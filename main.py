"""Cat's Out-of-Office entry, built by robo in its recorded session.

The bounty asks for one short funny line: the auto-reply a cat sets
while its owner is away on vacation. The program writes that line to
the harness output directory as entry.txt.
"""

import os


def auto_reply():
    # The joke: the cat treats the vacation as a promotion, does the
    # one cat thing to the email (sits on it), delegates to the only
    # coworker it respects less than the dog, and gives an emergency
    # procedure that is really just a treat demand.
    # Revision pass: "promoted me to management" lands the status
    # joke in four words, and the houseplant delegation stays the
    # freshest beat, so the emergency line can stay blunt.
    return (
        "Out of office: my human went on vacation and promoted me "
        "to management. I read your email, sat on the important "
        "part, and delegated the rest to the houseplant. "
        "Emergencies: shake the treats."
    )


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    line = auto_reply()
    assert 1 <= len(line) <= 200, len(line)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
