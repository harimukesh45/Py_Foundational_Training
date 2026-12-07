import time
import tracemalloc

from src.log_reader import read_logs


# Generate 100,000 log records
def generate_large_log():

    with open("data/large_server.log", "w") as file:

        for i in range(100000):

            if i % 2 == 0:
                level = "ERROR"
            else:
                level = "INFO"

            file.write(
                f"2026-12-03 09:00:00,{level},Payment,500\n"
            )


# Method 1: Explicit loop
def using_loop(logs):

    errors = []

    for log in logs:

        if log["level"] == "ERROR":

            errors.append(log)

    return errors


# Method 2: List comprehension
def using_comprehension(logs):

    return [
        log for log in logs
        if log["level"] == "ERROR"
    ]


# Measure execution time and memory
def measure_performance(func):

    tracemalloc.start()

    start = time.perf_counter()

    logs = read_logs("data/large_server.log")

    result = func(logs)

    end = time.perf_counter()

    current, peak = tracemalloc.get_traced_memory()

    tracemalloc.stop()

    print("Total errors:", len(result))

    print(f"Execution time: {end - start:.4f} seconds")

    print(f"Peak memory: {peak / (1024 * 1024):.2f} MB")