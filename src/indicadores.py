from pathlib import Path
import pandas as pd

pasta_data = Path(__file__).parent.parent / "data"

df = pd.read_csv(pasta_data / "comentarios.csv")

df["publicacao"] = pd.to_datetime(
    df["publicacao"],
    errors="coerce",
    utc=True
)

print("\nDIAGNÓSTICO DA BASE")

print(f"Total de comentários: {len(df)}")

print(f"Vídeos distintos: {df['video_id'].nunique()}")

print(f"Canais distintos: {df['canal'].nunique()}")

print(
    f"Comentários duplicados: "
    f"{df['comentario_id'].duplicated().sum()}"
)

print("\nPeríodo da coleta:")

print(f"Primeiro comentário: {df['publicacao'].min()}")
print(f"Último comentário: {df['publicacao'].max()}")

print("\nComentários por vídeo:")

comentarios_por_video = (
    df.groupby("titulo_video")
    .size()
    .sort_values(ascending=False)
)

print(comentarios_por_video)

print("\nComentários por ano:")

comentarios_por_ano = (
    df.groupby(df["publicacao"].dt.year)
    .size()
)

print(comentarios_por_ano)