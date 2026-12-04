#Function with *args
# Problem: Write a function that takes variable number of arguments and
#  returns their sum.

def sum_all(*args):
    
    return sum(args)

print("Sum of all args: ",sum_all(1,2,3))
# print(sum_all(1,2,3,4))
# print(sum_all(1,2,3,4,5,6))

