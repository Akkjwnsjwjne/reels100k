
import os
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.environ["IG_ACCESS_TOKEN"]
IG_ID = os.environ["IG_USER_ID"]
VERSION = os.environ["API_VERSION"]

CONTAINER_ID = "18138630655760461"

confirmacao = input("Publicar o Reel agora? (s/n): ")

if confirmacao.lower() != "s":
    print("Publicacao cancelada.")
    exit()

response = requests.post(
    f"https://graph.facebook.com/{VERSION}/{IG_ID}/media_publish",
    headers={"Authorization": f"Bearer {TOKEN}"},
    data={"creation_id": CONTAINER_ID},
    timeout=60
)

if response.ok:
    print("REEL PUBLICADO COM SUCESSO!")
    print(response.json())
else:
    print("Erro:", response.text)
