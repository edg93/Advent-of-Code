import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.patches import Rectangle

def draw(G, R, C, filename=None):
    fig, ax = plt.subplots(figsize=(C / 3 + 1, R / 3 + 1))
    segments = []
    for (r, c), ch in G.items():
        if ch == '#':
            ax.add_patch(Rectangle((c - 0.5, r - 0.5), 1, 1, color='0.35'))
        elif ch == '.':
            ax.plot(c, r, 'o', color='tab:red', ms=3)
        else:
            for dr, dc in CONNECTS[ch]:
                segments.append([(c, r), (c + dc / 2, r + dr / 2)])
    ax.add_collection(LineCollection(segments, colors='tab:blue', linewidths=2, capstyle='round'))
    ax.set_xlim(-0.5, C - 0.5)
    ax.set_ylim(R - 0.5, -0.5)          # row 0 at the top
    ax.set_aspect('equal')
    ax.axis('off')
    if filename:
        fig.savefig(filename, dpi=150, bbox_inches='tight')
    else:
        plt.show()

def score(G):
    return sum(BASE[ch] * (1 + r + 1000 * c) for (r, c), ch in G.items() if ch not in {'#','.'})

def candidates(G, r, c):
    required, impossible = set(), set()
    for dr, dc in DIR:
        nb = G.get((r + dr, c + dc))                 # None outside the grid
        if nb == '.':
            continue                                 # undecided: open
        if (-dr, -dc) in CONNECTS.get(nb, set()):
            required.add((dr, dc))                   # neighbour points at us
        else:
            impossible.add((dr, dc))                 # edge, '#' or a trace pointing elsewhere
    return [s for s, dirs in CONNECTS.items() if required <= dirs and not dirs & impossible]


def fill_gaps(G, todo):
    """Only re-check '.' cells next to something that changed. Returns the cells it filled."""
    todo = set(todo)
    filled = []
    while todo:
        r, c = todo.pop()
        for dr, dc in DIR:
            cell = (r + dr, c + dc)
            if G.get(cell) != '.':
                continue
            fits = candidates(G, *cell)
            if not fits:
                return None
            if len(fits) == 1:
                G[cell] = fits[0]
                filled.append(cell)
                todo.add(cell)
    return filled

def small_loop(G, cells, total):
    """Follow the path through each newly filled cell; True if it closes too early."""
    seen = set()
    for start in cells:
        if start in seen:
            continue
        prev, cur, length = None, start, 0
        while True:
            seen.add(cur)
            length += 1
            (r, c) = cur
            nxt = [(r+dr, c+dc) for dr, dc in CONNECTS[G[cur]] if (r+dr, c+dc) != prev]
            prev, cur = cur, nxt[0]
            if cur == start:
                return length < total
            if G.get(cur, '.') == '.' or cur in seen:
                break
    return False

def solve(G,open_cells, changed, total):
    filled = fill_gaps(G, changed)
    if filled is None or small_loop(G, changed + filled, total):
        return None
    open_cells = open_cells - set(changed) - set(filled)
    if not open_cells:
        return G
    cell = min(open_cells, key=lambda cell: (len(candidates(G, *cell)), cell))
    for shape in candidates(G, *cell):
        G2 = dict(G)
        G2[cell] = shape
        result = solve(G2, open_cells, [cell], total)
        if result is not None:
            return result
    return None

BASE = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
DIR = ((0,-1),(0,1),(-1,0),(1,0))
U, D, L, R_ = (-1, 0), (1, 0), (0, -1), (0, 1)
CONNECTS = {
    '|': {U, D},
    '-': {L, R_},
    'F': {D, R_},
    '7': {D, L},
    'L': {U, R_},
    'J': {U, L},
}

for file in ["AoC2026_09_test.txt", "AoC2026_09_data.txt"]:
    with open(file) as f:
        data = f.read().splitlines()
    ans = [0, 0]
    
    R,C = len(data),len(data[0])
    G = {}
    for r,line in enumerate(data):
        for c,ch in enumerate(line):
            G[(r,c)] = ch
                
    #show(G, R, C)
    total = sum(ch != '#' for ch in G.values())

    fill_gaps(G, list(G))
    ans[0] = score(G)
    
    open_cells = {cell for cell, ch in G.items() if ch == '.'}
    ans[1] = score(solve(dict(G), open_cells,[], total))
    
    print(ans)
