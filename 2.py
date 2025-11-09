def solve():
    n, k = map(int, input().split())
    s = input()
    
    total_count = 0
    freq_map = [0] * 26
    distinct_count = 0
    
    for i in range(k):
        char_index = ord(s[i]) - ord('a')
        if freq_map[char_index] == 0:
            distinct_count += 1
        freq_map[char_index] += 1
        
    if distinct_count == k:
        total_count += 1
        
    for i in range(k, n):
        char_out_index = ord(s[i - k]) - ord('a')
        freq_map[char_out_index] -= 1
        if freq_map[char_out_index] == 0:
            distinct_count -= 1
            
        char_in_index = ord(s[i]) - ord('a')
        if freq_map[char_in_index] == 0:
            distinct_count += 1
        freq_map[char_in_index] += 1
        
        if distinct_count == k:
            total_count += 1
            
    print(total_count)

solve()