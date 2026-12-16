"""Find exact alternative AND drivers in small neighborhoods across a donor pool."""

import sys
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seed12.share import Share


class Divisors(Share):
    def saturate(self, inputs):
        super().saturate(inputs)
        # Canonical signals evaluate to zero on the all-zero assignment.
        # Thus intersection, both differences and union are already canonical.
        full = (1 << (1 << self.n)) - 1
        truth = [0] * self.original
        values = self.g.simulate(range(0, 2 * len(self.labels), 2))
        for t, x in zip(values, self.labels):
            truth[x // 2] = t ^ (full if x & 1 else 0)
        del values
        by_value = {v: i for i, v in enumerate(truth)}
        seen = set()

        def offer(t, a, b, inv):
            k = by_value.get(t, 0)
            if k <= self.n or k in (a // 2, b // 2):
                return
            edge = (a, b, inv)
            if edge not in self.edges[k]:
                self.edges[k].append(edge)

        def inspect(i, j):
            if (i, j) in seen or not i:
                return
            seen.add((i, j))
            left, right = truth[i], truth[j]
            t = left & right
            offer(t, i * 2, j * 2, 0)
            offer(left ^ t, i * 2, j * 2 + 1, 0)
            offer(right ^ t, i * 2 + 1, j * 2, 0)
            offer(left | right, i * 2 + 1, j * 2 + 1, 1)

        # Bound the work on large inputs. Find sibling and uncle pairs,
        # including alternatives whose implementation lives in another seed.
        limit = 110000 if self.n <= 12 else 24000
        visited = set()
        for path in inputs:
            todo = [x // 2 for x in self.physical[path]]
            while todo and len(seen) < limit:
                u = todo.pop()
                if u <= self.n or u in visited:
                    continue
                visited.add(u)
                family = set()
                for x in self.g.nodes[u - self.n - 1]:
                    v = x // 2
                    todo.append(v)
                    family.add(self.labels[v] // 2)
                    if v > self.n:
                        family.update(
                            self.labels[y // 2] // 2
                            for y in self.g.nodes[v - self.n - 1]
                        )
                for i, j in combinations(sorted(family), 2):
                    inspect(i, j)
