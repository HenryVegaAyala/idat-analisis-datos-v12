import pandas as pd
from sklearn.linear_model import LinearRegression

# Cargar los datos desde un archivo CSV
df = pd.read_csv('datos_salarios.csv')

X = df[["experiencia", "estudios"]]
y = df["salario"]

# Crear el modelo de regresión lineal
modelo = LinearRegression()
modelo.fit(X, y)

# Realizar predicciones
nueva_consulta = pd.DataFrame({"experiencia": [4], "estudios": [5]})  # Ejemplo de nueva consulta
salario_predicho = modelo.predict(nueva_consulta)

# Mostrar las ventas predichas
print(f"Salario predicho: {salario_predicho[0]}")
print(f"Coeficiente: {modelo.coef_}")
print(f"Intercepto (ordenada al origen): {modelo.intercept_}")
print(f"R^2 (coeficiente de determinación): {modelo.score(X, y)}")