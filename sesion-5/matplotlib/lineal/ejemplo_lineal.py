import matplotlib.pyplot as plt

plt.style.use("seaborn-v0_8-whitegrid")

tienda_sur = [100, 120, 130, 150, 170]
tienda_norte = [90, 110, 120, 140, 160]

plt.plot(tienda_sur, label='Sur')
plt.plot(tienda_norte, label='Norte')

plt.title('Ejemplo de lineal')
plt.xlabel('Tiempo')
plt.ylabel('Ejemplo')

plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
