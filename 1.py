def solve_test_case():
    """
    Solves a single test case for the Two Sum problem.
    """
    try:
        # 1. Read N (number of jerseys) and K (required sum)
        n, k = map(int, input().split())
        
        # 2. Read the list of jersey numbers
        jerseys = list(map(int, input().split()))
        
        # 3. Initialize the two pointers
        left = 0
        right = n - 1
        
        found = False
        
        # 4. Loop while the pointers haven't crossed
        while left < right:
            current_sum = jerseys[left] + jerseys[right]
            
            if current_sum == k:
                # Found it!
                found = True
                break
            elif current_sum < k:
                # Sum is too small, need a bigger number
                left += 1
            else: # current_sum > k
                # Sum is too big, need a smaller number
                right -= 1
                
        # 5. Print the result
        if found:
            print("Yes")
        else:
            print("No")
            
    except EOFError:
        pass
    except Exception as e:
        # print(f"An error occurred: {e}")
        pass

t = int(input())
for _ in range(t):
    solve_test_case()