import pandas as pd

resultado = pd.read_csv('ventas_enero.csv')

ordenamiento = resultado.sort_values(["vendedor", 'precio_unitario'], ascending=[False, True])

print(ordenamiento)