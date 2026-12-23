def serve_chai():
    yield "Masala Tea: Cup 1" #     Yield -> will give one value at a time
    yield "Ginger Tea: Cup 2"
    yield "Eliachi Tea: Cup 3"

stall = serve_chai() # stall will have the refernce of serve_chai method
# for chai in stall:
    # print(chai)


def chai_list():
    return ["Cup 1","Cup 2","Cup 3"] # 

# chai = chai_list()
# print(chai)

def get_chai_gen():
    yield "Cup 1"
    yield "Cup 2"
    yield "Cup 3"

chai = get_chai_gen() # chai will get generator object
print(next(chai))
print(next(chai))
print(next(chai))
# print(next(chai)) # It will give error as no value found in memory