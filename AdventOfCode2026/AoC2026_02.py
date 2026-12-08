from collections import Counter
# --- main ---

cycle = 'roygbv'

for file in ["AoC2026_02_test.txt","AoC2026_02_data.txt"]:
    with open(file) as f:
        data = f.read()
    ans = [0,0]
    
    pos = 0
    for goal in data:
        target = cycle.index(goal)
        ans[0] += (target-pos-1) % 6 + 1
        pos = target
    
    counter = Counter(data)
    ans[1] = counter['r']*6
    for letter in cycle[1:]:
        ans[1] += (counter[letter]-1)*6+5
    print(ans)