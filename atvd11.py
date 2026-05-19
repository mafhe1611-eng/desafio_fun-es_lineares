import pandas as pd

df = pd.read_csv("incidentes.csv")

ranking = df["Tipo_Incidente"].value_counts()

print(ranking)

ranking.to_csv("volumetria_seguranca.csv")