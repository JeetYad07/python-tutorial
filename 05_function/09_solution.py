#Generator Function with yield
# Problem: Write a generator function that yields even numbers 
# up to a specified limit.
# def even_generator(limit):
#     li = []
#     for i in range(2, limit+1, 2): # range-> start with 2, limit+1, 2 because last include nhi hota
#         li.append(i)
#     return li

def even_generator(limit):
    for i in range(2, limit + 1, 2):
        yield i

for num in even_generator(10):
    print(num)
# even_generator(20)
