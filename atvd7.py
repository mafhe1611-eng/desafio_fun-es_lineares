import pandas as pd

df = pd.DataFrame({
    "Aluno": ["Ana", "Bruno", "Carlos", "Diana", "Eduardo"],
    "Nota_Logica": [8, 7, 9, 6, 10],
    "Nota_Python": [9, 8, 7, 6, 10]
})

resumo = df[["Nota_Logica", "Nota_Python"]].describe()

print(resumo)

resumo.to_csv("resumo_desempenho.csv")