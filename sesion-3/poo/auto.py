# Modelo de un auto
class Auto:
    def __init__(self, marca, modelo, color): # Esto es un constructor
        self.marca = marca  # Esto es un atributo
        self.modelo = modelo # Esto es un atributo
        self.color = color # Esto es un atributo

    def encender_auto(self):
        print(f"El auto {self.marca} {self.modelo} está encendido.")

    def apagar_auto(self):
        print(f"El auto {self.marca} {self.modelo} está apagado.")

    def encender_radio(self):
        print(f"El radio del auto {self.marca} {self.modelo} está encendido.")


# Declarando dos objetos de la clase Auto
auto_ejemplo_1 = Auto("Toyota", "Corolla", "Rojo")
auto_ejemplo_1.encender_auto()
auto_ejemplo_1.apagar_auto()

auto_ejemplo_2  = Auto("Hyundai", "Elantra", "Azul")
auto_ejemplo_2.encender_auto()
auto_ejemplo_2.encender_radio()