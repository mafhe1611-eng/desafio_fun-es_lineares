import pandas as pd

df = pd.DataFrame({
    "Projeto": ["A", "B", "C", "D"],
    "Valor_Contrato_R$": [10000, 15000, 12000, 20000],
    "Custo_Desenvolvimento_R$": [7000, 8000, 6000, 12000]
})

df["Lucro_Liquido_R$"] = df["Valor_Contrato_R$"] - df["Custo_Desenvolvimento_R$"]

print(df)

df.to_csv("lucratividade_projetos.csv", index=False)