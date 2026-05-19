import pandas as pd

df = pd.DataFrame({
    "Funcionario": ["Ana", "Bruno", "Carlos", "Diana"],
    "Horas_Dedicadas": [4, 6, 8, 10]
})

df["Nota"] = 0.5 * df["Horas_Dedicadas"] + 2

print(df)

df.to_csv("resultado_certificacoes.csv", index=False)