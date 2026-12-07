from src.comparison import using_comprehension, using_loop
from src.sales_reader import read_sales
from src.analytics import *


def main(): 

    sales = read_sales("data/sales.csv")


    # 1. Revenue per category
    print("\n--- Revenue Per Category ---")

    result = revenue_per_category(sales)

    for category, revenue in result.items():

        print(category, ":", revenue)


    # 2. Top-N customers
    print("\n--- Top 3 Customers ---") 

    customers = top_customers(sales, 3)

    for customer, amount in customers:

        print(customer, ":", amount)


    # 3. High and low value orders
    print("\n--- High and Low Value Orders ---")

    high, low = partition_orders(sales, 2000)

    print("High value orders:")

    for order in high:

        print(order["order_id"], order["revenue"])

    print("Total high value orders:", len(high))

    print("\nLow value orders:")

    for order in low:

        print(order["order_id"], order["revenue"])

    print("Total low value orders:", len(low))


    # 4. Month-wise sales
    print("\n--- Monthly Sales ---")

    monthly = monthly_sales(sales)

    for month, revenue in monthly.items():

        print(month, ":", revenue)


    # 5. Repeat customers
    print("\n--- Repeat Customers ---")

    repeat = repeat_customers(sales)

    for customer, count in repeat.items():

        print(customer, ":", count)


    # 6. Average basket value
    print("\n--- Average Basket Value ---")

    average = average_basket(sales)

    print("Average:", average)

    print("TASK 2")

    sales = read_sales("data/sales.csv")

    print("\n--- Average Order Value ---")

    average = average_using_mean(sales)

    print("Average:", average)


    print("\n--- Region and City Wise Orders ---")

    result = region_city_count(sales)

    for region, cities in result.items():

        print(region)

        for city, count in cities.items():

            print("   ", city, ":", count)

    print("task 3")

    sales = read_sales("data/sales.csv")

    print("\n--- Valid Sales Records ---")

    for order in sales:

        print(
            order["order_id"],
            order["customer"],
            order["revenue"]
        )

    print("\nTotal valid records:", len(sales))

    print("\n--- Revenue Per Category ---")

    result = revenue_per_category(sales)

    for category, revenue in result.items():

        print(category, ":", revenue)

    print("\nPipeline completed successfully!")

    print("task 4")
    sales = read_sales("data/sales.csv")

    print("\nTotal valid records:", len(sales))

    print("\n1. Revenue Per Category")
    print(revenue_per_category(sales))

    print("\n2. Top 3 Customers")
    print(top_customers(sales, 3))

    print("\n3. High and Low Value Orders")
    high, low = partition_orders(sales, 2000)
    print("High:", len(high))
    print("Low:", len(low))

    print("\n4. Monthly Sales")
    print(monthly_sales(sales))

    print("\n5. Repeat Customers")
    print(repeat_customers(sales))

    print("\n6. Average Basket Value")
    print(round(average_basket(sales), 2))

    print("\n7. Average Using Mean")
    print(round(average_using_mean(sales), 2))

    print("\n8. Region and City Wise Orders")
    print(region_city_count(sales))

    print("Task 5")

    sales = read_sales("data/sales.csv")

    print("\n--- Using Comprehension ---")

    result1 = using_comprehension(sales)

    print(result1)


    print("\n--- Using Normal Loop ---")

    result2 = using_loop(sales)

    print(result2)


    print("\n--- Comparison ---")

    if result1 == result2:

        print("Both results are equal")

    else:

        print("Results are different")

if __name__ == "__main__":
    main()