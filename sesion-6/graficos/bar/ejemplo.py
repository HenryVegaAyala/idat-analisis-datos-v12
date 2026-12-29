import pandas as pd
import matplotlib.pyplot as plt

plt.style.use("seaborn-v0_8-whitegrid")

# Cargar los datos desde el archivo CSV
df = pd.read_csv('sueldos.csv')

# Crear el gráfico de barras
bars = plt.bar(
    df["nombre"],
    df["sueldo"],
    color=["#ffcce6", "red", "green"],
)
plt.title("Sueldos de Empleados")
plt.xlabel("Nombre")
plt.ylabel("Sueldo")

for bar, sueldo in zip(bars, df["sueldo"]):
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() / 2,
        f"{sueldo}",
        ha="center",
        va="bottom",
        fontsize=10,
        fontweight="bold",
    )

plt.show()