import pandas as pd
from scipy import stats

df = pd.read_csv('encuestas.csv')

a = df[df['grupo'] == 'A']['puntaje']
b = df[df['grupo'] == 'B']['puntaje']

respuesta = stats.ttest_ind(a, b)
t, p = respuesta

print(f"t: {t:.2f}, p: {p:.4f}")