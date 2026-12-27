"""One step moves a single plate along an entire available straight run.

Plate numbers are zero-based, starting on the stand. In the discrete model
0 is the home end of a stroke and m its far end. 'out' denotes separation.
"""
from collections import deque


def stops(m):
    """Where the lower plate must be for each interval of its upper neighbour."""
    return tuple(m if i % 2 == 0 else 0 for i in range(m))


def solution(n, m=3, short=False):
    assert n >= 1 and m >= 3 and m % 2
    pos = [0] * n
    def take(i, target):
        if pos[i] == target:
            return
        if not i:
            pos[i] = target
            yield (i, target)
            return
        d = 1 if target > pos[i] else -1
        while pos[i] != target:
            j = min(pos[i], pos[i] + d)
            yield from take(i - 1, stops(m)[j])
            pos[i] += d
            yield (i, pos[i])
    for i, t in take(n - 1, m):
        # All returns to zero during disassembly happen at an interior
        # tick above. The shortened channels end those returns at 1/2.
        if short and t==0:
            assert i+1<n and 0<pos[i+1]<m and all(q==m for q in pos[:i])
            t=.5
        yield (i, 'out' if i == n - 1 and t == m else t)
    for i in reversed(range(n - 1)):
        yield (i, 'out')


def count(n, m=3):
    """Includes all removals, merging the last stroke with the first exit."""
    assert n >= 1 and m >= 3 and m % 2
    first = repeat = 1
    for _ in range(1, n):
        repeat = m + (m - 1) * repeat
        first += repeat
    return first + n - 1


def neighbours(q, m):
    """Independent model. A full slide must satisfy both adjacent interfaces."""
    for i, x in enumerate(q):
        if i + 1 < len(q) and q[i+1] not in range(m):
            continue
        for d in (-1, 1):
            t = x
            while 0 <= t + d <= m:
                if i and q[i-1] != stops(m)[min(t, t+d)]:
                    break
                t += d
                yield q[:i] + (t,) + q[i+1:]


def bfs(n, m=3):
    """Distance to first exit (the final segment runs straight out)."""
    start = (0,) * n
    queue = deque([(start, 0)])
    seen = {start}
    while queue:
        q, distance = queue.popleft()
        if q[-1] == m:
            return distance
        for p in neighbours(q, m):
            if p not in seen:
                queue.append((p, distance+1))
                seen.add(p)
    raise RuntimeError("no exit")


if __name__ == '__main__':
    for m in (3, 5, 7):
        for n in range(1, 9 if m == 3 else 6):
            moves = list(solution(n, m))
            d = bfs(n, m)
            print(f'{m=} {n=} first={d} total={len(moves)}')
            assert d + n - 1 == len(moves) == count(n, m)
