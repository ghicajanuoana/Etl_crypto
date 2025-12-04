import requests
from datetime import datetime

def extract_data():
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
    response = requests.get(url)
    data = response.json()

    record = {
        "timestamp_utc": datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S'),
        "price_usd": data["bitcoin"]["usd"]
    }

    print("Extracted:", record)
    return record
