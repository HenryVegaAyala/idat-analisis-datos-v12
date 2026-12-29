import matplotlib.pyplot as plt

plt.style.use("seaborn-v0_8-whitegrid")

plt.figure(figsize=(10, 8))

plt.subplot(2, 2, 1)
plt.plot([1, 2, 3, 4], [1, 4, 9, 16])
plt.title("Gráfico 1")
plt.xlabel("Tiempo")
plt.ylabel("Cantidad")

plt.subplot(2, 2, 2)
plt.bar(["A", "B", "C", "D"], [5, 7, 3, 8])
plt.title("Gráfico 2")
plt.xlabel("Categorías")
plt.ylabel("Cantidad")

plt.subplot(2, 2, 3)
plt.pie([30, 20, 50], labels=["A", "B", "C"], autopct="%1.1f%%")
plt.title("Gráfico 3")

plt.subplot(2, 2, 4)

plt.tight_layout()

plt.savefig("cuadrante.png", dpi=300) # Exportar una figura a un archivo PNG con resolución de 300 dpi

plt.show()


