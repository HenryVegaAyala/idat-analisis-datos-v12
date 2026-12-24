# Importa la biblioteca matplotlib para crear y mostrar gráficos.
import matplotlib.pyplot as plt

# Contiene los valores numéricos que se dibujarán en el eje vertical.
data = [10, 25, 18, 20, 30]

# Define las etiquetas que representan cada periodo en el eje horizontal.
months = ["Enero", "Febrero", "Marzo", "Abril", "Mayo"]

# Aplica un estilo claro con cuadrícula suave para mejorar la presentación.
plt.style.use("seaborn-v0_8-whitegrid")

# Crea la figura y los ejes, configurando su tamaño y resolución.
fig, ax = plt.subplots(figsize=(9, 5.5), dpi=120)

# Dibuja la línea con color azul, marcadores circulares y grosor destacado.
ax.plot(
    months,
    data,
    color="#2563EB",          # Establece el color de la línea.
    linewidth=2.5,           # Define el grosor de la línea.
    marker="o",              # Usa puntos circulares como marcadores.
    markersize=7,            # Ajusta el tamaño de los marcadores.
    markerfacecolor="#FFFFFF", # Pinta el interior de los marcadores de blanco.
    markeredgewidth=2,       # Define el grosor del borde de los marcadores.
)

# Añade un relleno transparente debajo de la línea para dar profundidad.
ax.fill_between(months, data, min(data) - 5, color="#2563EB", alpha=0.08)

# Asigna el título principal y configura su tamaño, peso y separación.
ax.set_title("Tendencia mensual", fontsize=16, fontweight="bold", pad=16)

# Nombra el eje horizontal y controla el tamaño y la separación del texto.
ax.set_xlabel("Mes", fontsize=11, labelpad=10)

# Nombra el eje vertical y controla el tamaño y la separación del texto.
ax.set_ylabel("Valor", fontsize=11, labelpad=10)

# Amplía el rango vertical para evitar que los puntos queden pegados al borde.
ax.set_ylim(min(data) - 5, max(data) + 5)

# Coloca explícitamente los meses como posiciones del eje horizontal.
ax.set_xticks(months)

# Oculta las líneas verticales de la cuadrícula para mantener una apariencia limpia.
ax.grid(axis="x", visible=False)

# Elimina el borde superior para reducir elementos visuales innecesarios.
ax.spines["top"].set_visible(False)

# Elimina el borde derecho para lograr un diseño más profesional.
ax.spines["right"].set_visible(False)

# Cambia el color del borde izquierdo a un gris suave.
ax.spines["left"].set_color("#CBD5E1")

# Cambia el color del borde inferior a un gris suave.
ax.spines["bottom"].set_color("#CBD5E1")

# Recorre cada mes y su valor para agregar una etiqueta numérica encima del punto.
for month, value in zip(months, data):
    ax.annotate(
        f"{value}",             # Convierte el número en el texto visible.
        (month, value),         # Ubica la etiqueta sobre el punto correspondiente.
        xytext=(0, 9),          # Desplaza la etiqueta nueve puntos hacia arriba.
        textcoords="offset points", # Interpreta xytext como una separación en puntos.
        ha="center",            # Centra el texto horizontalmente sobre el punto.
        fontsize=9,             # Define el tamaño del texto.
        fontweight="bold",      # Hace que los valores se destaquen.
        color="#1E293B",        # Usa un gris oscuro y elegante para las etiquetas.
    )

# Ajusta automáticamente los márgenes para que ningún elemento quede cortado.
fig.tight_layout()

# Abre la ventana y muestra la gráfica final.
plt.show()