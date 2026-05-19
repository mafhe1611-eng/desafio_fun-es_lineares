import pandas as pd

df = pd.read_csv("trafego_rede.csv")

media = df["Consumo_GB"].mean()

print("-" * 30)

print(f"Média de consumo: {media:.2f} GB")