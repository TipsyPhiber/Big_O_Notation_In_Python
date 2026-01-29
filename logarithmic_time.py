def binary_search(data, target):
    low = 0
    high = len(data) - 1
    
    while low <= high:
        # Cut in half
        mid = (low + high) // 2
        
        if data[mid] == target:
            return True
        elif data[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
            
    return False

#(List MUST be sorted)
my_sorted_list = [1, 3, 5, 7, 88, 11]
list.sort
print(binary_search(my_sorted_list, 55)) # Output True or False