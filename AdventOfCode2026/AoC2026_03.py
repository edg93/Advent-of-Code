# --- main ---

for file in ["AoC2026_03_test.txt","AoC2026_03_data.txt"]:
    with open(file) as f:
        data = f.read().splitlines()
    ans = [0,0]
    pts = {(r, c) for r, row in enumerate(data) for c, ch in enumerate(row) if ch == '#'}
    
    for r, c in pts:
        for r1,c1 in pts:
            if r==r1 and c==c1:
                continue
            dr = r1-r
            dc = c1-c
            if dr >= 0 and dc> 0 and (r+dc,c-dr) in pts and (r1+dc,c1-dr) in pts:
                ans[1] += 1
                ans[0] += (dr==0)
        
    print(ans)