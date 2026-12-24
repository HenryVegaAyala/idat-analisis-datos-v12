import pandas as pd

df_venta_enero = pd.read_csv('ventas_enero.csv')
df_venta_febrero = pd.read_csv('ventas_febrero.csv')

resultado = pd.concat([df_venta_enero, df_venta_febrero], ignore_index=True)

print(resultado)