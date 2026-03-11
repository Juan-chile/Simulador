import csv
import random
from datetime import datetime, timedelta

channels = [
    "TikTok Ads",
    "YouTube Ads",
    "LinkedIn Ads",
    "Google Ads",
    "Facebook Ads"
]

countries = [
    "USA",
    "Canada",
    "UK",
    "Germany",
    "Spain",
    "Australia",
    "Brazil"
]

output_file = "1.- Generadores de datos aleatorios/marketing_campaigns.csv"

with open(output_file, "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow([
        "campaign_id",
        "channel",
        "country",
        "budget",
        "start_date",
        "end_date"
    ])

    campaign_id = 1

    for channel in channels:
        for country in countries:

            start = datetime(2024, 1, 1)
            end = start + timedelta(days=90)

            writer.writerow([
                campaign_id,
                channel,
                country,
                random.randint(2000, 20000),
                start.date(),
                end.date()
            ])

            campaign_id += 1

print("marketing_campaigns.csv generado")