import pandas as pd

pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
pd.set_option('display.width', None)

df_csv = pd.read_csv('ventas_enero.csv')
print(df_csv.head())

print("")

df_xlsx = pd.read_excel('Diciembre - Estudiantes_con_grupos.xlsx')
print(df_xlsx.head())

print("--")

print(df_xlsx["Correo"])