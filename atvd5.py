import pandas as pd

df = pd.read_csv("estoque.csv")

alto_custo = df[df["Preco_Unitario"] > 500]

print("PRODUTOS DE ALTO CUSTO")
print("-" * 40)
print(alto_custo)

alto_custo.to_csv("hardware_alto_custo.csv", index=False)

print("Arquivo 'hardware_alto_custo.csv' criado com sucesso!")