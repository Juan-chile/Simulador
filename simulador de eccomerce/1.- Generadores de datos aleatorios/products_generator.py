import csv
import random

categories = {
    "Electronics": (50, 900),
    "Fashion": (20, 200),
    "Home": (15, 300),
    "Sports": (25, 250),
    "Beauty": (10, 120)
}

output_file = "1.- Generadores de datos aleatorios/products.csv"

with open(output_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([
        "product_id",
        "product_name",
        "category",
        "price",
        "cost"
    ])

    product_id = 1

    for category, price_range in categories.items():

        for i in range(10):

            price = round(random.uniform(*price_range), 2)
            cost = round(price * random.uniform(0.4, 0.7), 2)

            writer.writerow([
                product_id,
                f"{category}_product_{i+1}",
                category,
                price,
                cost
            ])

            product_id += 1

print("products.csv generado")