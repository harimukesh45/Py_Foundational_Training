from datetime import timedelta
from src.invoice import Invoice


def calculate_due_date(invoice_date):

    return invoice_date + timedelta(days=30)


def calculate_overdue_days(due_date, current_date):

    difference = current_date.date() - due_date.date()

    return max(0, difference.days)

def get_overdue_invoices(invoices, current_date):

    overdue = []

    for invoice in invoices:

        due_date = calculate_due_date(
            invoice.invoice_date
        )

        days = calculate_overdue_days(
            due_date, current_date
        )

        if days > 0:

            overdue.append((invoice, days))

    return sorted(
        overdue,
        key=lambda x: (x[1], x[0].amount),
        reverse=True
    )

def find_invoice_by_id(invoices, invoice_id) -> Invoice | None:

    for invoice in invoices:

        if invoice.invoice_id == invoice_id:
            return invoice

    return None


def display_invoice(invoice):

    # Guard clause
    if invoice is None:
        print("Invoice not found")
        return

    print("Invoice ID:", invoice.invoice_id)
    print("Customer:", invoice.customer_name)
    print("Amount:", invoice.amount)
    print("Invoice Date:", invoice.invoice_date.date())