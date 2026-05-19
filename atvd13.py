import pandas as pd

df = pd.read_csv("data_center.csv")

criticos = df[df["Temperatura_C"] > 75]

print("SERVIDORES EM ALERTA")
print(criticos)

criticos.to_csv("alertas_manutencao.csv", index=False)