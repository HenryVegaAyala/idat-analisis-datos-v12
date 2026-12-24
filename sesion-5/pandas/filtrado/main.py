import pandas as pd

resultado = pd.read_csv('ventas_enero.csv')

filtrado = resultado[(resultado['id_cliente'] == 'C001') & (resultado['precio_unitario'] > 500)]

print(filtrado)