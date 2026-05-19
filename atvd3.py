import pandas as pd

df = pd.read_csv("funcionarios.csv")

df_filtrado = df[df["Empresa_Anos"] > 2]

print("FUNCIONÁRIOS COM MAIS DE 2 ANOS")
print("-" * 40)
print(df_filtrado)

df_filtrado.to_csv("funcionarios_auditoria.csv", index=False)