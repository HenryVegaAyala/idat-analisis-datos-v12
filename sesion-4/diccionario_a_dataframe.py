import pandas as pd

data = {
    "nombres": ["Juan", "Ana", "Pedro", "Luisa"],
    "edades": [25, 30, 35, 28],
    "ciudades": ["Madrid", "Barcelona", "Valencia", "Sevilla"]
}

df = pd.DataFrame(data)

print(df)