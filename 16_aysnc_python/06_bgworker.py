import threading
import asyncio
import time

def background_worker():
    while True:
        time.sleep(1)
        print(f"Logging the system Health!")

async def fetch_order():
    await asyncio.sleep(3)
    print(f"Order fetched!")

thread = threading.Thread(target=background_worker,daemon=True)
thread.start()
# thread.join()
asyncio.run(fetch_order())