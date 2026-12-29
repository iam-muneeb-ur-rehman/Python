"""Limit parallel requests with a semaphore (Python 3.11+)."""

import asyncio


async def request(number, limit, active):
    async with limit:
        active.append(number)
        print(f"request {number} starts, {len(active)} running")
        await asyncio.sleep(0.05)
        active.remove(number)


async def main():
    limit, active = asyncio.Semaphore(2), []
    async with asyncio.TaskGroup() as group:
        for number in range(1, 6):
            group.create_task(request(number, limit, active))


asyncio.run(main())
