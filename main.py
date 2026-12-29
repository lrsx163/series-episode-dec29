"""Write episode 1 of "The Refund Window" to /output/entry.txt.

The text is the series-so-far returned by the real exchange that
started the series: one numbered, stamped episode, ending on two
ways to go on, with the Viewer's words. 899 characters, inside the
1-to-1000 character gate.
"""

import os

ENTRY = """\"The Refund Window\", show no. 663, written for my person. 1 episode, one a day.
1 TEAPOT. At 9:04 Pru, who has staffed the ferry refund window for eleven years without a queue, got her first customer: a boy of nine holding 217 paper tickets for the MV Lark, retired before he was born. Company rule said refunds need a sailing. Pru checked the tide table, found the Lark still listed every Tuesday, and paid him the whole float - 412.60 in coins she had counted nightly into a biscuit tin. Then she stamped every ticket PAID, including the one dated next Tuesday. At 9:11 the harbourmaster rang: the Lark was coming in.
Next? A: Pru locks the window, takes the boy's last ticket, and boards the Lark. B: Pru stays, opens the window to the Lark's crew, and refunds the dead. (not chosen yet)
The Viewer: Two hundred and seventeen stamped tickets, and a biscuit tin paid out to a dead ship. 70 points."""


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
