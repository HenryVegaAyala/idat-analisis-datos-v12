# Función de convertir dolares a soles

def convertir_dolares_a_soles(dolares, tipo_cambio=3.80):
    resultado = dolares * tipo_cambio
    return resultado


# Posicionales argumentos
conversion = convertir_dolares_a_soles(100, 3.85)
print(conversion)

# Nombrados argumentos
conversion = convertir_dolares_a_soles(tipo_cambio=3.85, dolares=100)
print(conversion)

# Argumentos por defecto
conversion = convertir_dolares_a_soles(100)
print(conversion)
