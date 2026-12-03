import os
from dotenv import load_dotenv
import requests
import pandas as pd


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

# Extração dos comentários

url_comentarios = "https://www.googleapis.com/youtube/v3/commentThreads"

comentarios = []

for video in videos:

    video_id = video["video_id"]

    params_comentarios = {
        "part": "snippet",
        "videoId": video_id,
        "key": api_key,
        "maxResults": 100,
        "textFormat": "plainText"
    }

    print(f"Coletando comentários: {video_id}")

    try:
        resposta = requests.get(
            url_comentarios,
            params=params_comentarios,
            timeout=30
        )

    except requests.RequestException:
        print("Falha na conexão.")
        continue

    if resposta.status_code == 200:

        dados = resposta.json()

        for item in dados["items"]:

            comentario_principal = item["snippet"]["topLevelComment"]
            snippet = comentario_principal["snippet"]

            comentario = {
                "comentario_id": comentario_principal["id"],
                "video_id": video_id,
                "titulo_video": video["titulo"],
                "canal": video["canal"],
                "comentario": snippet["textDisplay"],
                "curtidas": snippet["likeCount"],
                "publicacao": snippet["publishedAt"]
            }

            comentarios.append(comentario)

    else:
        erro = resposta.json().get("error", {})
        motivos = erro.get("errors", [])
        motivo = motivos[0].get("reason") if motivos else ""

        if motivo == "commentsDisabled":
            print("Comentários desativados.")
        elif motivo in ("quotaExceeded", "dailyLimitExceeded"):
            print("Cota da API atingida.")
            break
        else:
            print(f"Erro: {resposta.status_code} - {motivo}")

print(f"\nTotal de vídeos: {len(videos)}")
print(f"Total de comentários coletados: {len(comentarios)}")

# Transformação dos dados

df_videos = pd.DataFrame(videos)
df_comentarios = pd.DataFrame(comentarios)

# Tratamento dos vídeos

if not df_videos.empty:

    df_videos = df_videos.drop_duplicates(
        subset=["video_id"]
    )

    df_videos["descricao"] = df_videos["descricao"].fillna("")

    df_videos["publicacao"] = pd.to_datetime(
        df_videos["publicacao"],
        errors="coerce",
        utc=True
    )

# Tratamento dos comentários

if not df_comentarios.empty:

    df_comentarios = df_comentarios.drop_duplicates(
        subset=["comentario_id"]
    )

    df_comentarios = df_comentarios.dropna(
        subset=["comentario"]
    )

    df_comentarios["comentario"] = (
        df_comentarios["comentario"].str.strip()
    )

    df_comentarios = df_comentarios[
        df_comentarios["comentario"] != ""
    ]

    df_comentarios["publicacao"] = pd.to_datetime(
        df_comentarios["publicacao"],
        errors="coerce",
        utc=True
    )

# Armazenamento dos dados

os.makedirs("data", exist_ok=True)

df_videos.to_csv(
    "data/videos.csv",
    index=False,
    encoding="utf-8-sig"
)

df_comentarios.to_csv(
    "data/comentarios.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nPipeline ETL finalizado!")
print(f"Vídeos tratados: {len(df_videos)}")
print(f"Comentários tratados: {len(df_comentarios)}")
print("Arquivos CSV exportados com sucesso.")