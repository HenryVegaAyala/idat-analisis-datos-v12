import pandas as pd

resultado = pd.read_csv('ventas_enero.csv')

print(resultado.duplicated().sum())

resultado = resultado.drop_duplicates()
print(resultado)