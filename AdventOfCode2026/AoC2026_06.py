from collections import defaultdict
from fractions import Fraction

def place(pos, targets, light):
    (x1, y1), (x2, y2), (x3, y3) = pos['1'], pos['2'], pos['3']
    (X1, Y1), (X2, Y2), (X3, Y3) = targets['1'], targets['2'], targets['3']

    ux, uy, vx, vy = x2 - x1, y2 - y1, x3 - x1, y3 - y1   # before
    Ux, Uy, Vx, Vy = X2 - X1, Y2 - Y1, X3 - X1, Y3 - Y1   # after

    # M = [U V] · [u v]^-1
    det = ux*vy - uy*vx
    a = Fraction(Ux*vy - Vx*uy, det)
    b = Fraction(Vx*ux - Ux*vx, det)
    c = Fraction(Uy*vy - Vy*uy, det)
    d = Fraction(Vy*ux - Uy*vx, det)

    x, y = pos[light]
    qx, qy = x - x1, y - y1
    return X1 + a*qx + b*qy, Y1 + c*qx + d*qy

def find_grid(links, start):
    # fix an orientation: start at 0, one neighbour at +1 (right), a perpendicular one at +1j (up)
    e = next(iter(links[start]))
    n = next(x for x in links[start] if x != e and links[x] & links[e] - {start})
    pos = {start: 0, e: 1, n: 1j}

    changed = True
    while changed:
        changed = False
        for a in list(pos):
            placed = [b for b in links[a] if b in pos]

            # rule 1: keep going in the same direction
            for b in placed:
                step = pos[b] - pos[a]                  # always ±1 or ±1j
                for x in links[b] - pos.keys():
                    if links[x] & links[a] == {b}:      # x and a share no square
                        pos[x] = pos[b] + step
                        changed = True

            # rule 2: complete the square
            for b in placed:
                for c in placed:
                    sb, sc = pos[b] - pos[a], pos[c] - pos[a]
                    if sb != sc and sb != -sc:          # different, not opposite -> perpendicular
                        for d in (links[b] & links[c]) - {a} - pos.keys():
                            pos[d] = pos[b] + sc
                            changed = True

    return {l: (int(p.real), int(p.imag)) for l, p in pos.items()}

for file in ["AoC2026_06_test.txt","AoC2026_06_data.txt"]:
    with open(file) as f:
        data = f.read().splitlines()
    ans = [0,0]
    
    links = defaultdict(set)
    for line in data:
        light, outputs = line.split('-')
        for out in outputs.split(','):
            links[light].add(out)
            links[out].add(light)
    
    #I remove the lights at the border until there is one light left, the centre.
    alive = set(links)
    while len(alive)>1:
        to_remove = {l for l in alive if len(links[l] & alive) != 4}
        if not to_remove:
            break
        alive -= to_remove
    ans[0] = int(alive.pop())
    
    pos = find_grid(links, str(ans[0]))
    if file == 'AoC2026_06_test.txt':
        targets = {'1': (11,20), '2':(10,22),'3': (12,20)}
        x, y = place(pos, targets, '7')  
    else:
        targets = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}
        x, y = place(pos, targets, '2026')
    ans[1] = f"{x},{y}"
    
    print(ans)