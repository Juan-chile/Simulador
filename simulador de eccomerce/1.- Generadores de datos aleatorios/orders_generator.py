import csv
import random
from datetime import datetime, timedelta

customers_file = "1.- Generadores de datos aleatorios/customers.csv"
products_file = "1.- Generadores de datos aleatorios/products.csv"

orders_file = "1.- Generadores de datos aleatorios/orders.csv"
order_items_file = "1.- Generadores de datos aleatorios/order_items.csv"

customers = []
products = []

with open(customers_file, encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        customers.append(row)

with open(products_file, encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        products.append(row)

orders = []
order_items = []

order_id = 1
order_item_id = 1

for customer in customers:

    num_orders = random.randint(0, 5)

    for _ in range(num_orders):

        order_date = datetime(2024, 1, 1) + timedelta(days=random.randint(0, 365))

        selected_products = random.sample(products, random.randint(1, 3))

        total = 0

        for product in selected_products:

            quantity = random.randint(1, 2)
            price = float(product["price"])

            total += price * quantity

            order_items.append([
                order_item_id,
                order_id,
                product["product_id"],
                quantity,
                price
            ])

            order_item_id += 1

        orders.append([
            order_id,
            customer["customer_id"],
            order_date.date(),
            customer["country"],
            customer["acquisition_channel"],
            round(total, 2)
        ])

        order_id += 1


with open(orders_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)

    writer.writerow([
        "order_id",
        "customer_id",
        "order_date",
        "country",
        "marketing_channel",
        "total_amount"
    ])

    writer.writerows(orders)


with open(order_items_file, "w", newline="", encoding="utf-8") as f:

    writer = csv.writer(f)

    writer.writerow([
        "order_item_id",
        "order_id",
        "product_id",
        "quantity",
        "price"
    ])

    writer.writerows(order_items)

print("orders.csv y order_items.csv generados")