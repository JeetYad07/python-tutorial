def local_chai():
    yield "Masala Chai"
    yield "Ginger Chai"

def imported_chai():
    yield "Matcha"
    yield "Oolong"

def full_chai():
    yield from local_chai()
    yield from imported_chai()

for chai in full_chai():
    print(chai)

# close half way generator

def chai_stall():
    try:
        while True:
            order = yield "Waiting for chai order"
    except:
        print("stall closed, No more chai")

stall = chai_stall()
print(next(stall))
stall.close() # cleanup