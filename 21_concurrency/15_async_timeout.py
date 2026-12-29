"""Give up on a slow coroutine (Python 3.11+)."""

import asyncio


async def slow_answer():
    await asyncio.sleep(5)


async def main():
    try:
        async with asyncio.timeout(0.1):
            await slow_answer()
    except TimeoutError:
        print("no answer in time, moving on")


asyncio.run(main())
