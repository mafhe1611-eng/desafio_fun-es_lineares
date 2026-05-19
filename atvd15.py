import pandas as pd

df = pd.read_csv("logs_sistema.csv")

criticos = df[df["Nivel"] == "CRITICAL"]

print("FALHAS CRÍTICAS")
print(criticos)

criticos.to_csv("auditoria_falhas_criticas.csv", index=False)