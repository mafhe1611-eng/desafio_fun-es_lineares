import pandas as pd

df = pd.DataFrame({
    "Trimestre": ["T1", "T2", "T3", "T4"],
    "Novos_Projetos": [3, 5, 2, 7]
})

df["Faturamento_Previsto_R$"] = 1200 * df["Novos_Projetos"] + 5000

print(df)

df.to_csv("previsao_faturamento.csv", index=False)