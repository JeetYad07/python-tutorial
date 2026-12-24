import asyncio
import time
from concurrent.futures import ThreadPoolExecutor

def check_stock(item):
    print(f"Checking {item} in store...")
    time.sleep(3) # Blocking operation
    return f"{item} stock: 43"

async def main():
    loop = asyncio.get_running_loop()
    with ThreadPoolExecutor() as pool:
        result = await asyncio.gather(
            loop.run_in_executor(pool, check_stock,"Masala Chai"),
            loop.run_in_executor(pool, check_stock,"Ginger Chai"),
            loop.run_in_executor(pool, check_stock,"Lemon Chai"),
        )
        
        print(result)

asyncio.run(main())