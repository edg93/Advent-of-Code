INF = float('inf')

def merge(ranges):
    out = []
    for a, b in sorted(ranges):
        if out and a <= out[-1][1] + 1:          # overlaps or touches the previous one
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return {(a, b) for a, b in out}

for file in ["AoC2026_11_test.txt", "AoC2026_11_data.txt"]:
    with open(file) as f:
        data = f.read().splitlines()
    ans = [0, 0]

    # part 1: run forward from 2026
    acc = 2026
    for line in data:
        instruction, *condition = line.split(' if ')
        if not condition or eval(condition[0]):
            acc = eval(instruction.split(' = ')[1])
    ans[0] = acc

    # part 2: run backward from 2026, tracking ranges of values
    ranges = {(2026, 2026)}
    for line in reversed(data):
        instruction, *condition = line.split(' if ')
        inverse = instruction.replace('+', '-').split(' = ')[1]   # 'acc + c' -> 'acc - c'; 'c - acc' is its own inverse

        if condition:
            _, op, t = condition[0].split()                       # e.g. 'acc', '<', '460'
            t = int(t)
            lo, hi = (-INF, t - 1) if op == '<' else (t + 1, INF) # values where the condition is true

        new_ranges = set()
        for a, b in ranges:
            a1 = eval(inverse, {'acc': a})
            b1 = eval(inverse, {'acc': b})
            a1, b1 = min(a1, b1), max(a1, b1)

            if not condition:
                new_ranges.add((a1, b1))
                continue

            # condition false: the line did nothing, values stay
            fa, fb = (max(a, t), b) if op == '<' else (a, min(b, t))
            if fa <= fb:
                new_ranges.add((fa, fb))

            # condition true: keep the undone values where it holds
            a1, b1 = max(a1, lo), min(b1, hi)
            if a1 <= b1:
                new_ranges.add((a1, b1))

        ranges = merge(new_ranges)

    ans[1] = sum(b - a + 1 for a, b in ranges)
    print(ans)