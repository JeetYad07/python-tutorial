# Function with **kwargs
# Problem: Create a function that accepts any number of keyword arguments 
# and prints them in the format key: value.

# def print_kwargs(name, power):
#     print("name: ", name, "power: ",power)

# print_kwargs(name="Shaktiman",power="Lazer")
# print_kwargs(name="Shaktiman")
# print_kwargs(name="Shaktiman",power="Lazer", enemy="Dr. Jhakal")

# here we get error: File "/Users/jeetyadav/Workspace/Python/05_function/08_solution.py", line 9, in <module>
#     print_kwargs(name="Shaktiman")
#     ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^
# TypeError: print_kwargs() missing 1 required positional argument: 'power'

def print_kwargs(**kwargs):
    for key, value in kwargs.items():
        print(f"{key} - {value}")



print_kwargs(name="Shaktiman",power="Lazer")
print_kwargs(name="Shaktiman")
print_kwargs(name="Shaktiman",power="Lazer", enemy="Dr. Jhakal")