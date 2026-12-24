import numpy as np


class Estudiante:
    """Representa a un estudiante y sus calificaciones."""

    def __init__(self, nombre, notas):
        self.nombre = nombre
        self.notas = np.array(notas)

    def calcular_promedio(self):
        """Calcula y devuelve el promedio de las notas."""
        return np.mean(self.notas)

    def evaluar(self):
        """Compatibilidad con el flujo mostrado: evalúa al estudiante."""
        return self.calcular_promedio()


maria = Estudiante("Maria", [14, 18, 15, 16])
print(f"Promedio de {maria.nombre}: {maria.calcular_promedio()}")
