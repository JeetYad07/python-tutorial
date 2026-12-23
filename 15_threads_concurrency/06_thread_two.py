import threading
import time

def prepare_chai(name,duration):
    print(f"Started making {name}....")
    time.sleep(duration)
    print(f"Completed making {name}.")

t1 = threading.Thread(target=prepare_chai,args=("Masala Tea", 2))
t2 = threading.Thread(target=prepare_chai,args=("Ginger Tea", 4))

start = time.time()
t1.start()
t2.start()

t1.join()
t2.join()

end = time.time()

print(f"Time taken to make tea: {end - start:.2f} seconds")