import pandas as pd

df = pd.DataFrame({
    "Provedor": ["AWS", "Azure", "Google Cloud"],
    "Preco_Mensal_R$": [500, 450, 600],
    "Espaco_GB": [100, 120, 150]
})

df["Custo_Por_GB_R$"] = df["Preco_Mensal_R$"] / df["Espaco_GB"]

print(df)

df.to_csv("analise_nuvem.csv", index=False)