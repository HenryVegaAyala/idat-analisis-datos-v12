import numpy as np


class Estudiante:
    """Clase: el molde que representa a cualquier alumno."""

    def __init__(self, nombre, notas):
        # Atributos: los datos que guarda el objeto
        self.nombre = nombre
        self.notas = np.array(notas)  # array de NumPy con las calificaciones

    def calcular_promedio(self):
        """Método: la acción, usa np.mean sobre las notas."""
        return np.mean(self.notas)

    def evaluar(self):
        """Muestra el resumen del estudiante usando calcular_promedio()."""
        promedio = self.calcular_promedio()
        estado = "Aprobado" if promedio >= 11 else "Desaprobado"
        print(f"Estudiante: {self.nombre}")
        print(f"Notas: {self.notas}")
        print(f"Promedio: {promedio:.2f}")
        print(f"Estado: {estado}")


# Flujo de ejecución
# 1. Crear el objeto
maria = Estudiante("Maria", [14, 18, 15, 16])

# 2. En __init__ se guarda: self.notas = np.array(notas)

# 3. Llamar al método
maria.evaluar()
