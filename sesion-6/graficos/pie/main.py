import matplotlib.pyplot as plt

plt.style.use("seaborn-v0_8-whitegrid")

# Datos de ejemplo
canales = ["Facebook", "Instagram", "Twitter", "LinkedIn"]
ventas = [120, 180, 90, 60]

plt.pie(ventas, labels=canales, autopct="%1.2f%%")
plt.title("Ventas por Canal de Marketing")
plt.show()
