def solve_test_case():
    n = int(input())
    arr = list(map(int, input().split()))
    
    result = [-1] * n
    stack = [] 
    
    for i in range(2 * n - 1, -1, -1):
        idx = i % n
        current_val = arr[idx]
        
        while stack and stack[-1] <= current_val:
            stack.pop()
            
        if i < n:
            if stack:
                result[idx] = stack[-1]
            
        stack.append(current_val)
        
    print(*result)

t = int(input())
for _ in range(t):
    solve_test_case()