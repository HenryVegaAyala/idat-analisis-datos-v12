import pandas as pd
from sklearn.cluster import KMeans

df = pd.read_csv('datos_clientes.csv')

X = df[['gasto_anual', 'visitas_mes']]

modelo = KMeans(n_clusters=2)

modelo.fit(X)

print(f"Etiquetas de los clusters: {modelo.labels_}")

vip = pd.DataFrame({'gasto_anual': [10000], 'visitas_mes': [20]})
print(f"Predicción del cluster para un cliente VIP: {modelo.predict(vip)}")