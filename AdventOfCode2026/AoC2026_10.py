import heapq
from collections import deque
import matplotlib.pyplot as plt
import numpy as np

DIR = ((0, 1), (0, -1), (1, 0), (-1, 0))
PLOT = False


def shelter_distances(G, shelters):
    """For every open cell: number of single steps to the nearest shelter."""
    dist = {s: 0 for s in shelters}
    queue = deque(shelters)
    while queue:
        r, c = queue.popleft()
        for dr, dc in DIR:
            nxt = (r + dr, c + dc)
            if nxt not in dist and G.get(nxt, '#') != '#':
                dist[nxt] = dist[(r, c)] + 1
                queue.append(nxt)
    return dist


def build_moves(G):
    """For every open cell: where a robot ends up after each direction in DIR."""
    moves = {}
    for (r, c), ch in G.items():
        if ch != '#':
            neighbours = [(r + dr, c + dc) for dr, dc in DIR]
            moves[(r, c)] = [n if G.get(n, '#') != '#' else (r, c) for n in neighbours]
    return moves


def fewest_instructions(moves, dist, robots, shelters):
    """A*: fewest instructions (all robots move together) until every robot is on a shelter."""
    start = tuple(robots)
    best = {start: 0}
    heap = [(max(dist[r] for r in start), 0, start)]      # (steps + bound, steps, state)
    while heap:
        _, steps, state = heapq.heappop(heap)
        if steps > best[state]:
            continue                                        # outdated entry
        if all(r in shelters for r in state):
            return steps
        for d in range(len(DIR)):
            nxt = tuple(moves[r][d] for r in state)
            if nxt != state and steps + 1 < best.get(nxt, float('inf')):
                best[nxt] = steps + 1
                heapq.heappush(heap, (steps + 1 + max(dist[r] for r in nxt), steps + 1, nxt))
    return None


def heatmap(G, R, C, shelters, robots, dist, ax, title=''):
    heat = np.full((R, C), np.nan)                          # NaN = wall or unreachable
    for (r, c), d in dist.items():
        heat[r, c] = d
    cmap = plt.get_cmap('magma_r').copy()
    cmap.set_bad('0.25')
    im = ax.imshow(heat, cmap=cmap, interpolation='nearest')
    sr, sc = zip(*shelters)
    ax.scatter(sc, sr, marker='s', s=40, facecolors='none', edgecolors='tab:cyan', linewidths=1.5, label='shelter')
    rr, rc = zip(*robots)
    ax.scatter(rc, rr, marker='o', s=30, color='tab:green', edgecolors='white', label='robot')
    ax.set_title(title)
    ax.set_xticks([]); ax.set_yticks([])
    plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04, label='steps to shelter')


def parse(block):
    lines = block.splitlines()
    G, shelters, robots = {}, set(), set()
    for r, line in enumerate(lines):
        for c, ch in enumerate(line):
            if ch == '@':
                robots.add((r, c))
            elif ch == 'S':
                shelters.add((r, c))
            G[(r, c)] = '.' if ch == '@' else ch
    return G, len(lines), len(lines[0]), shelters, robots


# --- main ---
for file in ["AoC2026_10_test.txt", "AoC2026_10_data.txt"]:
    with open(file) as f:
        regions = [parse(block) for block in f.read().split('\n\n')]
    ans = [1, 1]

    # every robot can reach exactly one shelter, so robots never meet
    for G, R, C, shelters, robots in regions:
        dist = shelter_distances(G, shelters)
        ans[0] *= sum(dist[robot] for robot in robots)
        ans[1] *= fewest_instructions(build_moves(G), dist, robots, shelters)

    if PLOT:
        fig, axes = plt.subplots(len(regions), 1, figsize=(8, 3.2 * len(regions)))
        for i, (ax, (G, R, C, shelters, robots)) in enumerate(zip(np.atleast_1d(axes), regions)):
            heatmap(G, R, C, shelters, robots, shelter_distances(G, shelters), ax, f'region {i}')
        np.atleast_1d(axes)[0].legend(loc='upper right', fontsize=7)
        fig.tight_layout()
        plt.show()

    print(ans)