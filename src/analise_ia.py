from pathlib import Path
import os
import requests
import json
import pandas as pd


url = "http://localhost:11434/api/generate"

# Carregamento dos comentários reais

caminho = Path(__file__).parent.parent / "data" / "comentarios.csv"
df_comentarios = pd.read_csv(caminho)

comentarios = (
    df_comentarios
    .dropna(subset=["comentario"])
    .to_dict("records")
)

print(f"Comentários disponíveis: {len(comentarios)}")

resultados = []

for item in comentarios:

    comentario = item["comentario"]
    prompt = f"""
    Você é um analista de percepção de marca educacional.

    Classifique o comentário abaixo.

    Comentário: {comentario}

    Regras de sentimento:
    - positivo: apresenta elogios.
    - negativo: apresenta reclamações.
    - neutro: apresenta perguntas ou informações sem opinião.
    - misto: apresenta elogios e reclamações.

    Identifique também o tema real do comentário,
    como matrícula, ensino, atendimento, mensalidade
    ou infraestrutura.

    Exemplo de resposta:
    {{
        "sentimento": "positivo",
        "tema": "Ensino",
        "resumo": "O aluno elogia a qualidade das aulas."
    }}

    Retorne apenas o JSON, em português.
    """

    dados = {
        "model": "qwen2.5:1.5b",
        "prompt": prompt,
        "stream": False,
        "format": "json",
        "options": {
            "temperature": 0
        }
    }

    print(f"Analisando: {comentario}")

    try:

        resposta = requests.post(
            url,
            json=dados,
            timeout=180
        )

        resposta.raise_for_status()

        resultado = resposta.json()

        analise = json.loads(resultado["response"])

        registro = {
            "comentario_id": item["comentario_id"],
            "video_id": item["video_id"],
            "titulo_video": item["titulo_video"],
            "canal": item["canal"],
            "comentario": comentario,
            "curtidas": item["curtidas"],
            "publicacao": item["publicacao"],
            "sentimento": analise.get("sentimento"),
            "tema": analise.get("tema"),
            "resumo": analise.get("resumo")
        }

        resultados.append(registro)

    except (requests.RequestException, ValueError):
        print("Erro ao processar comentário.")
        continue

# Transformação dos resultados

df_analise = pd.DataFrame(resultados)

# Armazenamento

pasta_data = Path(__file__).parent.parent / "data"

pasta_data.mkdir(exist_ok=True)

df_analise.to_csv(
    pasta_data / "analise_ia.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nAnálise finalizada!")
print(f"Comentários analisados: {len(df_analise)}")

print(df_analise)

if not df_analise.empty:
    print("\nDistribuição de sentimentos:")
    print(df_analise["sentimento"].value_counts())