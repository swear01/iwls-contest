"""ABC tables for binlog, using the shared fpexp2 table cache."""

from fpexp2_aig import TAB_SCRIPTS, embed_table

SCRIPTS = {
    "db": TAB_SCRIPTS["db"],
    "dc": "collapse; sop; fx; strash; dc2; dc2",
}


def rom(g, addr, values, width, script="db"):
    """values[i] for address i (addr LSB first) -> width output literals."""
    n = len(addr)
    cols = [
        sum(((values[i] >> j) & 1) << i for i in range(1 << n)) for j in range(width)
    ]
    const = {0: 0, (1 << (1 << n)) - 1: 1}
    var = list(dict.fromkeys(c for c in cols if c not in const))
    if var:
        bits = embed_table(g, var, n, addr, SCRIPTS[script])
        const.update(zip(var, bits))
    return [const[c] for c in cols]
