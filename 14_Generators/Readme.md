## Generator: which is going to yield something everytime

## Why we use Generator:

    You save memory
    you don't want the result immediately
    Lazy Evaluation

        def serve_chai():
            yield "Masala Tea: Cup 1" #     Yield -> will give one value at a time
            yield "Ginger Tea: Cup 2"
            yield "Eliachi Tea: Cup 3"


        def chai_list():
            return ["Cup 1","Cup 2","Cup 3"] #

### Infinte Generator:

    Useful for stream or real time system
