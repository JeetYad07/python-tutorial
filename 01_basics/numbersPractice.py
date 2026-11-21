# ## Practice Problems

# Beginner:

# - Add two numbers.
num1 = 5
num2 = 10
print(num1 + num2)
# - Check whether a number is even or odd.
def evenorodd(n):
    if n > 0:
        if n%2 == 0:
            print(f"{n} is even")
        else:
            print(f"{n} is odd")
    else:
        print(f"Please enter a valid {n}")
evenorodd(5)
evenorodd(0)
# - Find the square and cube of a number.
def square(n):
    return n**2
def cube(n):
    return n**3

print(square(3))
print(cube(4))
# - Convert Celsius to Fahrenheit.
def convertCtoF(temp):
    return temp * 9/5 + 32

print(convertCtoF(39))
# - Calculate the remainder of two numbers.
def calculateRem(n1,n2):
    return n1%n2
    # if n1 > n2:
    #     return n1%n2
    # else:
print("Remainder of two numbers",calculateRem(3,4))
# Intermediate:

# - Reverse a three-digit number.
def reverse_number(n):
    rev = 0
    while(n>0):
        rem = n % 10 
        rev = rev*10 + rem # why this step, it will reduce the dependency of counting digit
        n = n // 10 
        
    return rev
print(f"reverse of a no is {reverse_number(213)}")
# - Find the sum of digits of a number.

def sum(n):  # 12
    # if n > 0: # mistake one, not using loop, just checking condition
    #     s = 0  # using it i was makig initalize everytime
    #     rem = n%10
    #     s=s+rem
    #     n = n/10 # / will give float no
    s=0
    while(n>0):
        rem = n % 10
        s = s + rem
        n = n // 10
    return s

print(f"sum of all the digit of number is: {sum(123)}")
# - Check whether a number is prime.
# a natural number greater than 1 that has no positive divisors other than 1 and itself
def prime_number(n):
    if n > 1 & n % n== 0:
        return True
    else:
        return False
print(prime_number(4))        
# - Check whether a number is a palindrome.

# - Find the factorial of a number.