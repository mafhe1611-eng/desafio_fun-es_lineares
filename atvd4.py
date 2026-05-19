import pandas as pd

dados = {
    "Filial": ["São Paulo", "Rio de Janeiro", "Belo Horizonte", "Curitiba", "Salvador"],
    "Usuarios_Ativos": [10, 25, 15, 40, 8]}

df = pd.DataFrame(dados)


df["Custo_Total_R$"] = (df["Usuarios_Ativos"] * 15) + 80

print("RELATÓRIO DE CUSTO DE LICENCIAMENTO")
print("-" * 50)
print(df)

df.to_csv("custo_licenciamento.csv", index=False)

print("\nArquivo 'custo_licenciamento.csv' criado com sucesso!")