# if: Se cumple esto
# elif: Si no se cumple lo anterior, se cumple esto
# else: Si no se cumple nada de lo anterior, se cumple esto "Valor por defecto"

# Caso de uso: Calificación de un estudiante
nota = int(input("Ingresa la nota del estudiante (0-20): "))

if nota >= 18:
    print("Excelente")
elif nota >= 15:
    print("Muy bien")
elif nota >= 12:
    print("Regular")
else:
    print("Insuficiente")

# Caso de uso de Edad

edad = 15
if edad >= 18:
    print("Eres mayor de edad")
else:
    print("Eres menor de edad")