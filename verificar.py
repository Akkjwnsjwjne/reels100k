
import os
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.environ["IG_ACCESS_TOKEN"]
VERSION = os.environ["API_VERSION"]

CONTAINER_ID = "18138630655760461"

response = requests.get(
    f"https://graph.facebook.com/{VERSION}/{CONTAINER_ID}",
    headers={"Authorization": f"Bearer {TOKEN}"},
    params={"fields": "status_code,status"},
    timeout=30
)

print(response.json())
