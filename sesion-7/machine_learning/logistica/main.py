import pandas as pd
from sklearn.linear_model import LogisticRegression

# Cargar los datos desde un archivo CSV
df = pd.read_csv('datos_fuga.csv')

X = df[["antiguedad", "cuota_mensual"]]
y = df["fuga"]

# Crear el modelo de regresión logística
modelo = LogisticRegression()
modelo.fit(X, y)

# Realizar predicciones
nueva_consulta = pd.DataFrame({"antiguedad": [3], "cuota_mensual": [50]})  # Ejemplo de nueva consulta
fuga_predicha = modelo.predict(nueva_consulta)

# Mostrar las ventas predichas
print(f"Fuga predicha: {fuga_predicha[0]}")
print(f"Probabilidad de fuga: {modelo.predict_proba(nueva_consulta)}")
print(f"Coeficiente: {modelo.coef_}")
print(f"Intercepto (ordenada al origen): {modelo.intercept_}")
print(f"R^2 (coeficiente de determinación): {modelo.score(X, y)}")

if fuga_predicha[0] == 1:
    print("El cliente tiene alta probabilidad de fuga.")
else:
    print("El cliente tiene baja probabilidad de fuga.")