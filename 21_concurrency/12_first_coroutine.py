"""Your first coroutine."""

import asyncio


async def greet(name, delay):
    await asyncio.sleep(delay)
    return f"hello {name}"


async def main():
    print(await greet("Ali", 0.1))
    print(await greet("Sara", 0.1))


asyncio.run(main())
