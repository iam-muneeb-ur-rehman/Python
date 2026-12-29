"""Two workers share one asyncio queue."""

import asyncio


async def worker(name, queue, log):
    while True:
        job = await queue.get()
        await asyncio.sleep(0.02)
        log.append((name, job))
        queue.task_done()


async def main():
    queue, log = asyncio.Queue(), []
    for job in range(6):
        queue.put_nowait(job)
    workers = [asyncio.create_task(worker(name, queue, log)) for name in ("w1", "w2")]
    await queue.join()
    for task in workers:
        task.cancel()
    print(log)


asyncio.run(main())
