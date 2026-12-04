# Debugging Function Calls
# Problem: Create a decorator to print the function name
#  and the values of its arguments every time the function is called.


def debug(func):
    def wrapper(*args,**kwargs):
        args_value = ', '.join(str(arg) for arg in args)
        kwargs_value = ', '.join(f"{k} - {v}" for k,v in kwargs.items())
        print(f"calling {func.__name__} with arg {args_value} and {kwargs_value}") 
        return func(*args,**kwargs)
    
    return wrapper

@debug
def hello():
    return "This is hello func"
@debug
def greeting(name, greeting = "Hello!"):
    print(f"{greeting} - {name}")

hello()
greeting("Jeet",greeting="Hanji")