def multiplication_table(numbers):
    # Loop 1: The 'Rows' (Runs n times)
    for i in numbers:
        
        # Loop 2: The 'Columns' (Runs n times for EACH row)
        for j in numbers:
            result = i * j
            print(f"{i} * {j} = {result}")

# Test
# 3 items inputs = 9 print statements
multiplication_table([1, 2, 3,4,5,6,7,8,9,10])