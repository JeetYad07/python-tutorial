import threading

chai_stock = 0

def restore():
    global chai_stock
    for _ in range(100000):
        chai_stock += 1

threads = [threading.Thread(target=restore) for _ in range(3)]
for t in threads: t.start()
for t in threads: t.join()

print("Chai stock: ",chai_stock)