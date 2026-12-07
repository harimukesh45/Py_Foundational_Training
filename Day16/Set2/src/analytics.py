from itertools import groupby, chain, islice
from src.log_reader import read_logs
from collections import defaultdict
from functools import reduce
# Combine two log files
def combine_logs():

    logs1 = read_logs("data/server.log")
    logs2 = read_logs("data/server2.log")

    return chain(logs1, logs2)


# Filter only error records
def get_errors(logs):

    return [
        log for log in logs
        if log["level"] == "ERROR"
    ]


# Count errors per hour
def errors_per_hour(errors):

    sorted_errors = sorted(
        errors,
        key=lambda log: log["timestamp"][:13]
    )

    result = {}

    for hour, group in groupby(
        sorted_errors,
        key=lambda log: log["timestamp"][:13]
    ):

        result[hour] = len(list(group))

    return result


# Retrieve first 10 errors
def first_ten_errors(errors):

    return list(islice(errors, 10))


def group_errors_by_service(errors):

    grouped = defaultdict(list)

    for log in errors:

        service = log["service"]

        grouped[service].append(log["response_time"])

    return grouped


# Calculate average response time
def average_response_time(grouped):

    result = {
        service: sum(times) / len(times)
        for service, times in grouped.items()
    }

    return result

def maximum_using_reduce(logs):

    times = [
        log["response_time"]
        for log in logs
    ]

    return reduce(
        lambda a, b: a if a > b else b,
        times
    )


# Find maximum using max
def maximum_using_max(logs):

    times = [
        log["response_time"]
        for log in logs
    ]

    return max(times)