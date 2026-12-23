# import threading
# import time

# def cpu_heavy():
#     print(f"Crunching some numbers...")
#     total = 0
#     for i in range(10**9):
#         total += i
#     print("DONE.")
# if __name__ == "__main__":
#     start = time.time()
#     thread = [threading.Thread(target=cpu_heavy) for _ in range(2)]
#     [t.start() for t in thread]
#     [t.join() for t in thread]
#     end = time.time()

#     print(f"Time Taken: {end - start:.2f} seconds") # Time Taken: 59.47 seconds

# This code is not efficient in terms of memory, it has taken: 

# way to improve it

from multiprocessing import Process
import time

def cpu_heavy():
    print(f"Crunching some numbers...")
    total = 0
    for i in range(10**9):
        total += i
    print("DONE.")

if __name__ == "__main__":

    start = time.time()
    process_ = [Process(target=cpu_heavy) for _ in range(2)]
    [t.start() for t in process_]
    [t.join() for t in process_]
    end = time.time()

    print(f"Time Taken: {end - start:.2f} seconds") # Time Taken: 30.61 seconds