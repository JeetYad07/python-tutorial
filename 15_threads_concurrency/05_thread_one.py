import threading
import time

def boil_milk():
    print(f"Started milk boiling...")
    time.sleep(3)
    print(f"Done with milk boiling.")

def toast_bread():
    print(f"Toasting bun...")
    time.sleep(5)
    print(f"Bun is toasted.")

start = time.time()
thread1 = threading.Thread(target=boil_milk)
thread2 = threading.Thread(target=toast_bread)

thread1.start()
thread2.start()

thread1.join()
thread2.join()

end = time.time()

print(f"Breakfast is ready in :{end - start:.2f} seconds")