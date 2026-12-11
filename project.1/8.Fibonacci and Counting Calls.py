count = 0


def fib(n):
    global count
    count += 1

  
    if n == 0:
        return 0
    if n == 1:
        return 1

  
    return fib(n - 1) + fib(n - 2)



numbers = []

for i in range(8):
    numbers.append(fib(i))

print(numbers)



count = 0
result = fib(4)

print("fib(4) =", result)
print("Number of calls =", count)
