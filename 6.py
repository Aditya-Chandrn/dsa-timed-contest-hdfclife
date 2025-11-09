import sys


def solve():
    try:
        n_str = input().strip()
        if not n_str:
            return 
        n = int(n_str)
        
        line = input().strip()
        if not line:
            return
            
        balls = list(map(int, line.split()))

    except (IOError, EOFError, ValueError):
        return
    cylinder = [] 
    
    total_balls = 0
    results = [] 

    for k in balls:
        total_balls += 1

        if cylinder and cylinder[-1][0] == k:
            cylinder[-1][1] += 1
        else:
            cylinder.append([k, 1])

        while cylinder and cylinder[-1][0] == cylinder[-1][1]:
            
            value, count = cylinder.pop()
            
            total_balls -= count 

        results.append(str(total_balls))

    print(" ".join(results))

try:
    t = int(input().strip())
except (IOError, EOFError, ValueError):
    t = 0 
    
for _ in range(t):
    solve()