import pandas as pd

resultado = pd.read_csv('ventas_enero.csv')

print(resultado.isna().sum())