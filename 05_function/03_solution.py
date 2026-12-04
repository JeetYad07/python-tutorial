##Polymorphism in Functions
# Problem: Write a function multiply that multiplies two numbers, 
# but can also accept and multiply strings.

def multiply(p1,p2):
    return p1*p2

res = multiply('h',3)
res1 = multiply(3,'h')
print(res1)