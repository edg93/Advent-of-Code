def period(s):
    for p in range(1, len(s) + 1):
        if all(len(set(s[r::p]) - {'?'}) <= 1 for r in range(p)):
            return p

# --- main ---
for file in ["AoC2026_04_test.txt","AoC2026_04_data.txt"]:
    with open(file) as f:
        data = f.read().splitlines()
    ans = [0,0]
    
    #part1
    for instruction in data:
        ans[0] += period(instruction)

    #part2
    instruction = ''.join(data)
    ans[1] = period(instruction)
    
    print(ans)
