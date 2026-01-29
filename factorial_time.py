def get_permutations(elements):
    # Base Case: If only 1 item, there is only 1 way to order it.
    if len(elements) <= 1:
        return [elements]
    
    result = []
    
    # Loop: Pick each item to be the "First" one
    for i in range(len(elements)):
        current = elements[i]
        
        # Create a list of everyone ELSE
        remaining_elements = elements[:i] + elements[i+1:]
        
        # RECURSION: Ask to scramble the remaining elements
        for p in get_permutations(remaining_elements):
            result.append([current] + p)
            
    return result

# Test
# 3 items = 6 combinations (3 * 2 * 1)
print(get_permutations([1, 2, 3]))