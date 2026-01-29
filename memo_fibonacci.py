def fib_memo(n, mem={}):
    # 1. Check if we already have the answer
    if n in mem:
        return mem[n]

    # 2. Calculate if not found
    if n <= 1:
        ret = n
    else:
        ret = fib_memo(n - 1, mem) + fib_memo(n - 2, mem)
    
    # 3. Store and return
    mem[n] = ret
    return ret

print(fib_memo(50))