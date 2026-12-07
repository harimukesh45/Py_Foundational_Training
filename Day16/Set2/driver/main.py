from src.log_reader import read_logs
from src.analytics import *
from src.comparison import *
def main():

    logs = read_logs("data/server.log")

    for log in logs:

        print(log)

    logs = combine_logs()

    errors = get_errors(logs)

    print("\n--- Error Count Per Hour ---")

    result = errors_per_hour(errors)

    for hour, count in result.items():

        print(hour, ":00 -", count, "errors")

    print("\n--- First 10 Errors ---")

    first_errors = first_ten_errors(errors)

    for log in first_errors:

        print(
            log["timestamp"],
            log["service"],
            log["response_time"]
        )

    print("\nTotal Errors:", len(errors))

    print("TASK 3")

    logs = combine_logs()

    errors = get_errors(logs)

    grouped = group_errors_by_service(errors)

    print("\n--- Errors Grouped By Service ---")

    for service, times in grouped.items():

        print(service, ":", times)

    averages = average_response_time(grouped)

    print("\n--- Average Response Time ---")

    for service, avg in averages.items():

        print(f"{service}: {avg:.2f} ms")
    print("TASK 4")

    logs = list(combine_logs())

    result1 = maximum_using_reduce(logs)

    result2 = maximum_using_max(logs)

    print("Maximum using reduce:", result1, "ms")

    print("Maximum using max:", result2, "ms")

    if result1 == result2:

        print("Both results are equal")

    else:

        print("Results are different")

    print("TASK 5")

    generate_large_log()

    print("100,000 log records generated")

    print("\n--- Explicit Loop ---")

    measure_performance(using_loop)

    print("\n--- List Comprehension ---")

    measure_performance(using_comprehension)
if __name__ == "__main__":
    main()