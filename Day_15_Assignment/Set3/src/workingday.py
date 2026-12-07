from datetime import timedelta


def next_working_day(current_date, holidays):

    next_day = current_date + timedelta(days=1)

    while next_day.weekday() >= 5 or next_day.date() in holidays:

        next_day = next_day + timedelta(days=1)

    return next_day