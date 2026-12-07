import time
from concurrent.futures import (
    ThreadPoolExecutor,
    ProcessPoolExecutor
)


# I/O-bound task
def io_task(task_id):

    time.sleep(1)

    return f"Task {task_id} completed"


# CPU-bound task
def cpu_task(n):

    total = 0

    for i in range(n):
        total += i * i

    return total


# Sequential execution
def run_sequential(func, values):

    start = time.perf_counter()

    results = [func(value) for value in values]

    end = time.perf_counter()

    return end - start


# ThreadPoolExecutor execution
def run_thread_pool(func, values):

    start = time.perf_counter()

    with ThreadPoolExecutor(max_workers=4) as executor:

        results = list(executor.map(func, values))

    end = time.perf_counter()

    return end - start


# ProcessPoolExecutor execution
def run_process_pool(func, values):

    start = time.perf_counter()

    with ProcessPoolExecutor(max_workers=4) as executor:

        results = list(executor.map(func, values))

    end = time.perf_counter()

    return end - start