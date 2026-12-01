username = "Chaiaurcode" # scope where a variable is decalared It can func or global or block scope

def func():
    username = "chai"
    return username # here it didn't get variable def so it will check to it's parent which is gloabl var

# print(username)
# print(func())

x = 88

# def func1(y):
#     z = x + y
#     return z

# # print(x)
# # func1()

# print(func1(2))


# def func2():
#     global x # Avoid to use it real problem
#     x = 99 # override the val
#     # print(x)

# # func2()
# # print(x)

# climbing also called closure
# def f1():
#     x = 99
#     def f2():
#         print(x)
#     return f2

# res = f1()
# res()

def chaiCode(num):
    def actual(x):
        return x ** num
    return actual
f = chaiCode(2)
g = chaiCode(3)

print(f(3))
print(g(3))