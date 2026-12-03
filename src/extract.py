import os
from dotenv import load_dotenv
import requests

load_dotenv()

api_key = os.getenv("YOUTUBE_API_KEY")

if api_key:
    print("Chave de API carregada com sucesso.")
else:
    print("Erro: chave de API não encontrada.")
    exit()

# Configuração da API
url = "https://www.googleapis.com/youtube/v3/search"

params = {
    "part": "snippet",
    "q": "Uniderp",
    "key": api_key,
    "maxResults": 50,
    "type": "video"
}

# Lista para armazenar os vídeos
videos = []

# Quantidade máxima de páginas
max_paginas = 3

# Extração dos vídeos
for pagina in range(max_paginas):

    print(f"Coletando página {pagina + 1}...")

    resposta = requests.get(url, params=params, timeout=30)

    if resposta.status_code == 200:

        dados = resposta.json()
        items = dados["items"]

        for item in items:

            canal = item["snippet"]["channelTitle"]

            if canal.strip().lower() != "uniderp":

                video_id = item["id"]["videoId"]
                titulo = item["snippet"]["title"]
                descricao = item["snippet"]["description"]
                publicacao = item["snippet"]["publishTime"]

                video = {
                    "video_id": video_id,
                    "titulo": titulo,
                    "descricao": descricao,
                    "canal": canal,
                    "publicacao": publicacao,
                    "url": f"https://www.youtube.com/watch?v={video_id}"
                }

                videos.append(video)

            else:
                continue

        # Verifica se existe uma próxima página
        next_page = dados.get("nextPageToken")

        if next_page:
            params["pageToken"] = next_page
        else:
            break

    else:
        print(f"Erro na requisição: {resposta.status_code}")
        break

# Exibição dos resultados
for video in videos:
    print(video)

print(f"\nTotal de vídeos coletados: {len(videos)}")