def read_logs(filename):

    with open(filename, "r") as file:

        for line in file:

            try:

                timestamp, level, service, response_time = (
                    line.strip().split(",")
                )

                record = {
                    "timestamp": timestamp,
                    "level": level,
                    "service": service,
                    "response_time": int(response_time)
                }

            except ValueError as e:

                print("Invalid log:", line.strip())
                print("Reason:", e)

                continue

            else:

                yield record