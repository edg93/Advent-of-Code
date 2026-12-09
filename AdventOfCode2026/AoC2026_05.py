data = '[*6] [1->9] [9] [3] [0->4] [oct] [bksp] [/3] [*5]'.split()
test = '[9] [*9] [/2] [1->9] [oct] [bksp]'.split()

def press(button,n,limit=None):
    button = button[1:-1]
    if button == '':
        output = n
    elif button == 'bksp':
        output = n//10
    elif button == 'oct':
        output = int(oct(n)[2:])
    elif '->' in button:
        output = int(str(n).replace(button[0],button[-1]))
    elif '/' in button:
        output = n//int(button[-1])
    elif '*' in button:
        output = n*int(button[-1])
    else:
        output = int(str(n)+button[-1])
    if limit and output >limit:
        return n
    else:
        return output

# --- main ---
for buttons in (test,data):
    #part1
    results1 = set()
    buttons = buttons + ['[]']
    ans = [0,0]
    for b1 in buttons:
        n1 = press(b1,0)
        for b2 in buttons:
            n2 = press(b2,n1)
            for b3 in buttons:
                results1.add(press(b3,n2))
    ans[0] = sum(results1)
    #part2
    visited = {0}
    todo = [0]
    while todo:
        n = todo.pop()
        for b in buttons:
            n1 = press(b,n,limit=9999)
            if n1 not in visited:
                todo.append(n1)
                visited.add(n1)
    
    ans[1] = sum(visited)
    print(ans)
