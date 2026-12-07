from datetime import datetime
from src.invoice import *
from src.invoice_service import *
from zoneinfo import ZoneInfo
from src.timezone_service import *
from datetime import date
from src.workingday import *

def main():

    invoice = Invoice(
        101,
        "Arun",
        50000,
        datetime(2026, 11, 1)
    )

    current_date = datetime(2026, 12, 6)

    due_date = calculate_due_date(
        invoice.invoice_date
    )

    overdue_days = calculate_overdue_days(
        due_date, current_date
    )

    print("----- Invoice Details -----")

    print("Invoice ID:", invoice.invoice_id)

    print("Customer Name:", invoice.customer_name)

    print("Amount:", invoice.amount)

    print("Invoice Date:", invoice.invoice_date.date())

    print("Due Date:", due_date.date())

    print("Current Date:", current_date.date())

    print("Overdue Days:", overdue_days)

    if overdue_days > 0:
        print("Status: Overdue")
    else:
        print("Status: Not Overdue")

    print("\n----- Task 2 -----")

    naive_time = datetime(2026, 12, 2, 12, 0)

    utc_time = datetime(
        2026, 12, 2, 12, 0,
        tzinfo=ZoneInfo("UTC")
    )

    india_time = convert_timezone(
        utc_time, "Asia/Kolkata"
    )

    new_york_time = convert_timezone(
        utc_time, "America/New_York"
    )

    print("Naive Time:", naive_time)

    print("Is Aware:", is_aware(naive_time))

    print("UTC Time:", utc_time)

    print("Is Aware:", is_aware(utc_time))

    print("India Time:", india_time)

    print("New York Time:", new_york_time)

    # Convert India time back to UTC

    back_to_utc = convert_timezone(
        india_time, "UTC"
    )

    print("Back to UTC:", back_to_utc)

    print("\n----- Task 3 -----")

    current_date = datetime(2026, 12, 4)

    holidays = [
        date(2026, 12, 7),
        date(2026, 12, 25)
    ]

    result = next_working_day(current_date, holidays)

    print("Current Date:", current_date.date())

    print("Next Working Day:", result.date())

    print("Day:", result.strftime("%A"))

    print("\n----- Task 4 -----")

    invoices = [
        Invoice(101, "Arun", 50000,
                datetime(2026, 11, 1)),

        Invoice(102, "Kumar", 30000,
                datetime(2026, 10, 27)),

        Invoice(103, "Ravi", 60000,
                datetime(2026, 11, 1))
    ]

    search_id = int(input("Enter Invoice ID: "))

    result = find_invoice_by_id(invoices, search_id)

    display_invoice(result)

    print("\n----- Task 5 -----")

    invoices = [
        Invoice(101, "Arun", 50000,
                datetime(2026, 11, 1)),

        Invoice(102, "Kumar", 30000,
                datetime(2026, 10, 27)),

        Invoice(103, "Ravi", 60000,
                datetime(2026, 11, 1)),

        Invoice(104, "Priya", 20000,
                datetime(2026, 11, 15)),

        Invoice(105, "Divya", 40000,
                datetime(2026, 10, 22))
    ]

    current_date = datetime(2026, 12, 6)

    result = get_overdue_invoices(
        invoices, current_date
    )

    for invoice, days in result:

        print("Invoice ID:", invoice.invoice_id)
        print("Customer:", invoice.customer_name)
        print("Amount:", invoice.amount)
        print("Overdue Days:", days)
        print("----------------------")
if __name__ == "__main__":
    main()

    