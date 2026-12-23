def chai_customer():
    print("Welcome! What chai would you like?")
    order = yield # wait for user to give input
    while True:
        print(f"Preparing: {order}")
        order = yield # wait for user to give input

stall = chai_customer()
next(stall) # start the generator

stall.send("Masala Chai")
stall.send("Ginger Tea")