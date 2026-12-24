
import pandas as pd

pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
pd.set_option('display.width', None)

df = pd.read_csv('../ventas_enero.csv')
recorte = df[["cantidad", "precio_unitario"]]

print(recorte.head())
