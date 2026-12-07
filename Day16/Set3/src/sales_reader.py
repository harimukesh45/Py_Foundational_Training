import csv

from src.EXCEPTION import DataQualityError


def read_sales(filename):

    sales = []

    with open(filename, "r") as file:

        reader = csv.DictReader(file)

        for row in reader:

            try:

                if not row["price"] or not row["price"].strip():

                    raise DataQualityError(
                        f"Missing price for order {row['order_id']}"
                    )

                row["price"] = float(row["price"])

                row["quantity"] = int(row["quantity"])

                row["revenue"] = row["price"] * row["quantity"]

            except DataQualityError as e:

                print("Data Quality Error:", e)

                continue

            except ValueError as e:

                print("Invalid numerical value:", e)

                continue

            else:

                sales.append(row)

    return sales