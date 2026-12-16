#!/usr/bin/env python3
"""Four-bit unsigned quotient via two overlapping covers, with zero divisor yielding 15.

Run python gen/seed11/div6.py compact output.aig. The odd-quotient test was
found with a depth-six AND/OR formula search. It allows each branch to mix
dividend and divisor bits instead of requiring a divisor decoder.
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


def build(style):
    g = AIG(8)
    a, b, c, d, e, f, g2, h = g.inputs
    _, B, C, D, E, F, G, H = (x ^ 1 for x in g.inputs)
    x, y = g.AND, g.OR
    # The first branch uses bitwise containment with corrections for the high bits.
    gate = x(y(d, H), x(y(b, F), y(G, c)))
    low = y(y(y(a, E), x(D, g2)), x(x(F, b), x(d, h)))
    allow = y(y(x(y(F, D), y(C, E)), x(d, G)), y(y(h, x(b, F)), x(x(g2, D), y(E, a))))
    first = x(x(gate, low), allow)
    # The second branch accepts only when a high dividend bit exceeds
    # its divisor counterpart. The two branches overlap on valid inputs.
    cross = y(x(c, G), x(d, H))
    row = y(y(x(C, f), x(h, d)), x(e, x(H, B)))
    select = y(y(x(y(g2, D), y(C, f)), y(h, b)), x(x(e, a), y(D, C)))
    second = x(select, x(cross, row))
    q0 = y(first, second)
    q2 = x(x(G, H), x(y(c, E), y(d, F)))
    q3 = x(x(G, H), x(F, y(d, E)))
    # For q1 the effective dividend has three bits. Select divisors 0..2,
    # divisor 3, then divisors 4..7 whose only possible odd quotient is 1.
    three = y(x(D, x(b, c)), x(d, C))
    le = (
        y(x(c, F), x(y(c, F), y(b, E)))
        if style == "flat"
        else x(y(c, F), y(x(c, F), y(b, E)))
    )
    small = x(y(b, E), y(c, F))
    q1 = y(
        y(x(x(G, H), x(x(e, f) ^ 1, small)), x(x(x(G, H), x(e, f)), three)),
        x(x(x(g2, H), d), le),
    )
    return g, [q0, q1, q2, q3]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("style", choices=["compact", "flat"])
    parser.add_argument("output")
    args = parser.parse_args()
    graph, out = build(args.style)
    print(graph.write(args.output, out), [graph.depth(v) for v in out])
