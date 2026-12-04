# ecursive Function
# Problem: Create a recursive function to calculate the factorial of a number.

# Recursive: Think about exist strategy

def factorial(n):
    if n == 0:
        return 1
    else: 
        return n * factorial(n - 1)

print(factorial(5))