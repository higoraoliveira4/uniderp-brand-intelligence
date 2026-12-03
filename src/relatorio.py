from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Configuração dos diretórios

raiz = Path(__file__).parent.parent

pasta_data = raiz / "data"
pasta_graficos = pasta_data / "graficos"

pasta_graficos.mkdir(parents=True, exist_ok=True)

# Carregamento dos dados

df = pd.read_csv(pasta_data / "comentarios.csv")

df["publicacao"] = pd.to_datetime(
    df["publicacao"],
    errors="coerce",
    utc=True
)

# Gráfico 1 - Comentários por ano

comentarios_por_ano = (
    df.groupby(df["publicacao"].dt.year)
    .size()
)

plt.figure(figsize=(12, 6))

comentarios_por_ano.plot(
    kind="bar",
    color="#2563EB"
)

plt.title("Uniderp - Comentários coletados por ano")
plt.xlabel("Ano")
plt.ylabel("Quantidade de comentários")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    pasta_graficos / "comentarios_por_ano.png",
    dpi=150
)

plt.close()

# Gráfico 2 - Vídeos com mais comentários

comentarios_por_video = (
    df.groupby("titulo_video")
    .size()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(14, 8))

comentarios_por_video.sort_values().plot(
    kind="barh",
    color="#2563EB"
)

plt.title("Top 10 vídeos por comentários coletados")
plt.xlabel("Quantidade de comentários")
plt.ylabel("Vídeos")
plt.tight_layout()

plt.savefig(
    pasta_graficos / "comentarios_por_video.png",
    dpi=150
)

plt.close()

print("Relatório gráfico gerado com sucesso!")
print(f"Gráficos disponíveis em: {pasta_graficos}")