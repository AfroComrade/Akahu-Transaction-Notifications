import json
import os
import requests
from datetime import datetime, timedelta
from dotenv import load_dotenv

load_dotenv()

def getTransactions():
    API_KEY = os.getenv("AKAHU_API_KEY")
    APP_TOKEN = os.getenv("AKAHU_APP_TOKEN")
    TRANSACTION_DAYS = int(os.getenv("TRANSACTION_DAYS"))

    fmt = "%Y-%m-%dT%H:%M:%S.%f"

    one_week_ago = (datetime.utcnow() - timedelta(days=TRANSACTION_DAYS)).strftime(fmt)[:-3]
    now = datetime.utcnow().strftime(fmt)[:-3]

    url = f"https://api.akahu.io/v1/transactions?start={one_week_ago}&end={now}"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "X-Akahu-Id": APP_TOKEN
    }

    response = requests.get(url, headers=headers)

    response.raise_for_status()

    data = response.json()
    textDump = json.dumps(data)
    return textDump