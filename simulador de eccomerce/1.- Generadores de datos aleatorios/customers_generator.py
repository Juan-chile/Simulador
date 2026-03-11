import csv
import random
from faker import Faker

fake = Faker()

customers_per_country = {
    "USA": 350,
    "Canada": 120,
    "UK": 150,
    "Germany": 130,
    "Spain": 110,
    "Australia": 70,
    "Brazil": 70
}

channels = [
    "TikTok Ads",
    "YouTube Ads",
    "LinkedIn Ads",
    "Google Ads",
    "Facebook Ads"
]

output_file = "1.- Generadores de datos aleatorios/customers.csv"

with open(output_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow([
        "customer_id",
        "first_name",
        "last_name",
        "email",
        "country",
        "signup_date",
        "acquisition_channel"
    ])

    customer_id = 1

    for country, qty in customers_per_country.items():
        for _ in range(qty):

            first = fake.first_name()
            last = fake.last_name()

            writer.writerow([
                customer_id,
                first,
                last,
                f"{first.lower()}.{last.lower()}@email.com",
                country,
                fake.date_between(start_date='-2y', end_date='today'),
                random.choice(channels)
            ])

            customer_id += 1

print("customers.csv generado")