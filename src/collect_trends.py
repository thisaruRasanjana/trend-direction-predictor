import time
import random
import pandas as pd
from pytrends.request import TrendReq

pytrends = TrendReq(hl='en-US', tz=360)

topics = [
    "Artificial Intelligence",
    "Cybersecurity",
    "Cloud Computing",
    "Python Programming",
    "Electric Vehicles",
    "Netflix",
    "Marvel movies",
    "Anime",
    "Gaming",
    "Music",
    "NBA",
    "Premier League",
    "Olympics",
    "World Cup",
    "Tennis",
    "Diabetes",
    "Weight Loss",
    "Yoga",
    "Mental Health",
    "Meditation",
    "Bitcoin",
    "Stock Market",
    "Inflation",
    "Interest Rates",
    "Gold Prices"
]

def fetch_topic(topic, max_retries=5):
    for attempt in range(max_retries):
        try:
            pytrends.build_payload([topic], timeframe='today 5-y')
            df = pytrends.interest_over_time()

            if df.empty:
                print(f"Skipping {topic}")
                return

            df = df.drop(columns=['isPartial'])
            filename = topic.replace(" ", "_")
            df.to_csv(f"data/raw/{filename}.csv")
            print(f"Saved {topic}")
            return

        except Exception:
            wait = (2 ** attempt) + random.uniform(0, 1)
            print(f"Retrying {topic} in {wait:.1f}s")
            time.sleep(wait)

for topic in topics:
    fetch_topic(topic)
    time.sleep(10)