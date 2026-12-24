import pandas as pd

df = pd.read_csv('ventas_enero.csv')

# Se aplica de manera directa
df.rename(columns={'vendedor': 'nombre_vendedor'}, inplace=True)

# No se aplica de manera directa, se debe asignar a una variable
df = df.rename(columns={'vendedor': 'nombre_vendedor'}, inplace=False)

print(df)