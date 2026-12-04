
import os
import requests
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.environ["IG_ACCESS_TOKEN"]
IG_ID = os.environ["IG_USER_ID"]
VERSION = os.environ["API_VERSION"]

BASE = f"https://graph.facebook.com/{VERSION}"
VIDEO = Path("videos/teste.mp4")

if not VIDEO.is_file():
    raise FileNotFoundError("Coloque teste.mp4 na pasta videos.")

headers = {
    "Authorization": f"Bearer {TOKEN}"
}

print("Verificando conexão...")

response = requests.get(
    f"{BASE}/{IG_ID}",
    headers=headers,
    params={"fields": "id,username"},
    timeout=30
)

if response.ok:
    print("Conta conectada:", response.json())
else:
    print("Falha na conexão:", response.text)
    exit()

print("Verificando suporte ao upload local...")

response = requests.post(
    f"{BASE}/{IG_ID}/media",
    headers=headers,
    data={
        "media_type": "REELS",
        "upload_type": "resumable"
    },
    timeout=30
)

if response.ok:
    print("Upload local disponível!")
    print(response.json())
else:
    print("Falha:", response.text)



if response.ok:
    upload_uri = response.json()["uri"]

    upload_headers = {
        "Authorization": f"OAuth {TOKEN}",
        "offset": "0",
        "file_size": str(VIDEO.stat().st_size),
        "Content-Type": "application/octet-stream"
    }

    print("Enviando vídeo local...")

    with VIDEO.open("rb") as arquivo:
        upload = requests.post(
            upload_uri,
            headers=upload_headers,
            data=arquivo,
            timeout=300
        )

    print("Status:", upload.status_code)
    print("Resposta:", upload.text)
