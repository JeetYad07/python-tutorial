# Lambda Function
# Problem: Create a lambda function to compute the cube of a number.

# A lambda in Python is a small, anonymous function that you write in one line.
#  It holds a single expression, and that expression's value is returned
#  automatically.

# lambda arguments: expression

cube = lambda x:x**3

# print(cube(3))

add = lambda x,y: x+y
# print(add(2,3))

# Where lambdas are most useful
# People usually pass a lambda straight into another function
#  instead of naming it:

nums = [1,2,3,4]

print(list(map(lambda x : x*2,nums)))
print(list(filter(lambda x : x%2 !=0,nums)))

from functools import reduce
print(reduce(lambda a,b: a+b,nums))