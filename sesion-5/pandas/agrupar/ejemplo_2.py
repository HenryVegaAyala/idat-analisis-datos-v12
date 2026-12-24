import pandas as pd

df_clientes = pd.read_csv('clientes.csv')
df_facturacion = pd.read_csv('facturacion.csv')

resultado = pd.merge(df_facturacion, df_clientes, on='id_cliente', how="inner")

agrupado = resultado.groupby("pais").agg(
    cantidad=("monto_total", "count"),
    promedio=("monto_total", "mean"),
    total_monto=("monto_total", "sum")
).reset_index()

print(agrupado)