"""Run coroutines together with gather."""

import asyncio
import time


async def fetch(page, delay):
    await asyncio.sleep(delay)  # stands for a web request
    return f"{page} loaded"


async def main():
    start = time.perf_counter()
    results = await asyncio.gather(fetch("home", 0.2), fetch("news", 0.1), fetch("shop", 0.2))
    print(results)
    print(f"{time.perf_counter() - start:.1f} s instead of 0.5 s")


asyncio.run(main())
