import pandas as pd

df = pd.read_csv("chamados.csv")

print(f"Pico máximo de chamados: {df['Quantidade_Chamados'].max()}")
print(f"Menor demanda de chamados: {df['Quantidade_Chamados'].min()}")