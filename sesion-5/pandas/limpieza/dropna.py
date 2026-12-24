import pandas as pd

resultado = pd.read_csv('ventas_enero.csv')

resultado.dropna(inplace=True)

print(resultado)