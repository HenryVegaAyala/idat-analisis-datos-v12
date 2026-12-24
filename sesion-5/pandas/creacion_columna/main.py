import pandas as pd

pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
pd.set_option('display.width', None)

resultado = pd.read_csv('ventas_enero.csv')

resultado["ingreso_total"] = resultado["precio_unitario"] * resultado["cantidad"]

print(resultado)