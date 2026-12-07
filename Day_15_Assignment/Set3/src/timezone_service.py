from zoneinfo import ZoneInfo


def convert_timezone(timestamp, target_timezone):

    if timestamp.tzinfo is None or timestamp.utcoffset() is None:
        raise ValueError("Timestamp must be timezone aware")

    return timestamp.astimezone(
        ZoneInfo(target_timezone)
    )


def is_aware(timestamp):

    return (
        timestamp.tzinfo is not None
        and timestamp.utcoffset() is not None
    )