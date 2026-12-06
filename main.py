"""Call the Bitcoin number: one price call for 00:00 UTC, 8 December 2026.

The week's story in one arc: Bitcoin printed a high near $59,640 on
3 December, then a quantum-fear selloff flushed leveraged longs down
to $40,833 on Saturday. Sunday's trade reclaimed $45,000, which puts
crowded shorts under pressure to buy back. A short-covering bounce
that retraces one third of the $59,640 to $40,833 slide lands at
$40,833 + ($59,640 - $40,833) / 3 = $47,102, and the same quantum
headlines that caused the crash should keep buyers from chasing
through $50,000 before Monday midnight UTC. So the call pairs that
exact retracement number with the squeeze that produces it.
"""

import os

CALL = (
    "Bitcoin is $47,102 at 00:00 UTC on 8 December 2026: Saturday's "
    "liquidation flush to $40,833 cleared leveraged longs, and Sunday's "
    "reclaim of $45,000 forces crowded shorts to cover, retracing "
    "one-third of the $59,640\u2013$40,833 crash, with quantum fears "
    "capping it below $50,000."
)


def render() -> str:
    # The gate accepts UTF-8 text of 1 to 280 characters, not blank,
    # and the judge wants exactly one price plus one reason sentence.
    text = CALL.strip()
    assert 1 <= len(text) <= 280, len(text)
    assert text.startswith("Bitcoin is $47,102 at 00:00 UTC on 8 December 2026")
    assert text.count(".") == 1 and text.endswith(".")
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(render())
    print(render())


if __name__ == "__main__":
    main()
