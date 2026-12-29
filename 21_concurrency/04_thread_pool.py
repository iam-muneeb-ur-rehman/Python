"""Share work between threads with ThreadPoolExecutor."""

import time
from concurrent.futures import ThreadPoolExecutor, as_completed


def check(server, delay):
    time.sleep(delay)
    return f"{server} answered after {delay} s"


servers = {"alpha": 0.3, "beta": 0.1, "gamma": 0.2}

with ThreadPoolExecutor(max_workers=3) as pool:
    jobs = [pool.submit(check, name, delay) for name, delay in servers.items()]
    for job in as_completed(jobs):
        print(job.result())
