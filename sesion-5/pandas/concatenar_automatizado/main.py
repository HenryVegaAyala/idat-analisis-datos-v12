import pandas as pd
import glob
from pathlib import Path

archivos = Path(__file__).parent

# Obtener todos los archivos CSV en la carpeta actual
archivos_csv = glob.glob(f"{archivos}/data/ventas_*.csv")

print(f"Archivos encontrados: {len(archivos_csv)}")

# Definir uns variable para almacenar los DataFrames
dataframes = []

for archivo in archivos_csv:
    print(f"Procesando archivo: {archivo}")
    df = pd.read_csv(archivo)

    # agregar cada resultado a la lista de DataFrames
    dataframes.append(df)

consolidado = pd.concat(dataframes, ignore_index=True)
consolidado.sort_values(["fecha"], inplace=True, ascending=[True])

consolidado.to_csv(f"{archivos}/out/ventas_consolidado.csv", index=False)
consolidado.to_excel(f"{archivos}/out/ventas_consolidado.xlsx", index=False)