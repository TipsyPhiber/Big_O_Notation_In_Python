def find_max(numbers):
    current_max = numbers[0]
    
    # The Loop: Runs 'n' times i.e. how many numbers there are
    for num in numbers:
        if num > current_max:
            current_max = num
    return current_max
print(find_max([10,5,20,3]))