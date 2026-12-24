import asyncio

async def brew_chai():
    print(f"Your chai is brewing...")
    await asyncio.sleep(3) # Non-Blocking operation
    print(f"Chai is ready")

asyncio.run(brew_chai())