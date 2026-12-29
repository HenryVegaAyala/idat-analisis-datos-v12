import matplotlib.pyplot as plt

plt.style.use("seaborn-v0_8-whitegrid")

# Datos de ejemplo
ciudades = ["Arequipa", "Cusco", "Lima", "Trujillo"]
ventas = [150, 200, 300, 250]

plt.bar(ciudades, ventas)
plt.title("Ventas por Ciudad")
plt.xlabel("Ciudad")
plt.ylabel("Ventas")
plt.show()