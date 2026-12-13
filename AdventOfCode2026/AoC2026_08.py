from math import isqrt

def char_at(seed, p):
    l = len(seed)
    while p >= l:
        q = p - l                           # position counted from the end of the seed
        i = (isqrt(8*q + 1) - 1) // 2       # block i: i(i+1)/2 <= q < (i+1)(i+2)/2
        o = q - i*(i+1)//2                  # offset inside block i
        p = 2*i - o                         # where that character was copied from
    return seed[p]

data = [('abcde',60,8),('hwsvcdtg',1510,16)] #seed, pw start, pw length

for seed, start, length in data:
    ans = [0,0]
    s = seed
    i = 0
    while len(s) < start+length:
        s += s[i:i+i+1:][::-1]
        i+=1
    ans[0] = s[start-1:start+length-1]
    shift = 100000000000000
    ans[1] = ''.join(char_at(seed, start + shift - 1 + k) for k in range(length))
    print(ans)
