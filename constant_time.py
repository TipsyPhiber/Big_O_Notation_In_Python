def get_90000_item(numbers):
    # Still O(1) - Instant access
    return numbers[8]

# Even with a list of 10 million items, this line runs instantly.
huge_list = list(range(10000000)) 
print(get_90000_item(huge_list))