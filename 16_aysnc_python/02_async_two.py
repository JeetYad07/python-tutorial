import asyncio
import time
async def brew(name):
    print(f"Brewing {name}...")
    await asyncio.sleep(3) # Non-Blocking
    # time.sleep(2) # Blocking operation
    print(f"{name} is ready..")

async def main():
    await asyncio.gather(
        brew("Masala Tea"),
        brew("Ginger Tea"),
        brew("Lemon Tea"),
    )

asyncio.run(main())