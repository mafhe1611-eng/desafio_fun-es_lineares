import pandas as pd

inventario =  {  
    "ID_Equipamento": [101, 102, 103, 104, 105],
    "Processador": ["Intel i5","Intel i7","AMD Ryzen 5","Intel i3","AMD Ryzen 7"],
    "Memoria_RAM_GB": [8, 16, 16, 4, 32],
    "Setor": ["Financeiro","RH","TI","Atendimento","Diretoria"] } 

df = pd.DataFrame(inventario)

df.to_csv("inventario_ti.csv", index=False) 

print("ATIVIDADE 1: EXPORTAÇÃO CSV")
print("-" * 40)
print(df)
print("Arquivo: 'inventario_ti.csv' criado com sucesso!")