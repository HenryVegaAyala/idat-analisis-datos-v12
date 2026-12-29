import pandas as pd
import numpy as np
from scipy import stats

# Cargar los datos desde un archivo CSV
df = pd.read_csv('heladeria.csv')

# Obtener la muestra
gastos = df['gasto']

# Calcular la media y la desviación estándar de la muestra
n = len(gastos)
media = np.mean(gastos)
desviacion = gastos.std(ddof=1)

print(f"Tamaño de la muestra: {n}")
print(f"Media muestral: {media:.2f}")
print(f"Desviación estándar muestral: {desviacion:.2f}")

# Error estándar
error_estandar = desviacion / np.sqrt(n)
print(f"Error estándar: {error_estandar:.2f}")

# Nivel de confianza (por ejemplo, 95%)
nivel_confianza = 0.95
t_critico = stats.t.ppf(nivel_confianza, df=n - 1)
print(f"Valor crítico t para un nivel de confianza del {nivel_confianza*100:.0f}%: {t_critico:.4f}")

margen = t_critico * error_estandar
print(f"Margen de error: {margen:.2f}")

limite_superior = media + margen
limite_inferior = media - margen
print(f"Intervalo de confianza del {nivel_confianza*100:.0f}%: ({limite_inferior:.2f}, {limite_superior:.2f})")

