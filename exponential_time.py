def fibonacci(n):
    # Base cases
    if n <= 1:
        return n
    
    # The Explosion: Calls itself twice
    return fibonacci(n - 1) + fibonacci(n - 2)

# Test
# Warning: Don't run this with n > 35, it will hang!
print(fibonacci(500)) 