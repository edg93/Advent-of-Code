
def locate(node):
    if node not in coordinates:
        kind, *args = instructions[node]
        if kind =='at':
            coordinates[node] = tuple(args)
        elif kind == 'between':
            (ax, ay), (bx, by) = locate(args[0]), locate(args[1])
            coordinates[node] = (ax + bx) // 2, (ay + by) // 2
        elif kind == 'from':
            ref, dx, dy = args
            x, y = locate(ref)
            coordinates[node] = x + dx, y + dy
    return coordinates[node]

def solve(instructions):
    coordinates = {}
    changed = True
    while changed:
        changed = False
        for node, (kind, *args) in instructions.items():
            known = coordinates.keys()
            if kind == 'at':
                if node not in known:
                    coordinates[node] = tuple(args)
                    changed = True
            elif kind == 'from':
                ref, dx, dy = args
                if ref in known and node not in known:
                    x, y = coordinates[ref]
                    coordinates[node] = x + dx, y + dy
                    changed = True
                elif node in known and ref not in known:
                    x, y = coordinates[node]
                    coordinates[ref] = x - dx, y - dy
                    changed = True
            elif kind == 'between':
                b, c = args
                if b in known and c in known and node not in known:
                    (bx, by), (cx, cy) = coordinates[b], coordinates[c]
                    coordinates[node] = (bx + cx) // 2, (by + cy) // 2
                    changed = True
                elif node in known and c in known and b not in known:
                    (ax, ay), (cx, cy) = coordinates[node], coordinates[c]
                    coordinates[b] = 2*ax - cx, 2*ay - cy
                    changed = True
                elif node in known and b in known and c not in known:
                    (ax, ay), (bx, by) = coordinates[node], coordinates[b]
                    coordinates[c] = 2*ax - bx, 2*ay - by
                    changed = True
                        
    return coordinates

for file in ["AoC2026_07_test.txt","AoC2026_07_data.txt"]:
    with open(file) as f:
        data = f.read().splitlines()
    ans = [0,0]
    instructions = {}
    for line in data:
        l = line.split()
        if 'between' in l:
            instructions[l[0]] = ('between',l[-3],l[-1])
        elif 'from' in l:
            x,y = l[-3].split(',')
            instructions[l[0]] = ('from',l[-1],int(x),int(y))
        else:
            x,y = l[-1].split(',')
            instructions[l[0]] = ('at',int(x),int(y))
    
    #alternative solution for part1
    #coordinates = {}
    #x,y = locate('SHOVEL')
    
    
    coordinates = solve(instructions)
    x,y = coordinates['SHOVEL']
    ans[0] = f"{x},{y}"
    print(ans)