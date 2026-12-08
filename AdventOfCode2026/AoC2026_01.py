from collections import Counter

# --- main ---

for file in ["AoC2026_01_test.txt","AoC2026_01_data.txt"]:
    with open(file) as f:
        data = [int(x) for x in f.read().splitlines()]
    
    ans = [0,0]
    nums = [n for n, _ in Counter(data).most_common()]

    ans[0] = nums[0]*nums[1]*nums[2]
    ans[1] = nums[-1]*nums[-2]*nums[-3]
    print(ans)