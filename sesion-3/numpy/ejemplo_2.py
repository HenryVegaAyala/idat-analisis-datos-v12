import numpy as np

lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

array = np.array(lista)

resultado = array[array > 5]

print(array > 5) # Masking
print(resultado) # Resultado final
