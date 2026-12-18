def functional_factorial(n):
    if n<=1:
        return 1
    else:
        return n* functional_factorial(n - 1)

print(functional_factorial(6))