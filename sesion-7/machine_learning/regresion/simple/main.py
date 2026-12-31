import pandas as pd
from sklearn.linear_model import LinearRegression

# Cargar los datos desde un archivo CSV
df = pd.read_csv('datos_marketing.csv')

X = df[["marketing"]]
y = df["ventas"]

# Crear el modelo de regresión lineal
modelo = LinearRegression()
modelo.fit(X, y)

# Realizar predicciones
nueva_consulta = pd.DataFrame({"marketing": [6]})  # Ejemplo de nueva consulta
ventas_predichas = modelo.predict(nueva_consulta)

# Mostrar las ventas predichas
print(f"Ventas predichas para marketing = 6k: {ventas_predichas[0]}")
print(f"Coeficiente: {modelo.coef_[0]}")
print(f"Intercepto (ordenada al origen): {modelo.intercept_}")
print(f"R^2 (coeficiente de determinación): {modelo.score(X, y)}")