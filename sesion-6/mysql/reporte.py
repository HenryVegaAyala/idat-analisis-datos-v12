import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine

carpeta = Path(__file__).parent
(carpeta / "out").mkdir(exist_ok=True)

# Conexión a MySQL
conexion = create_engine("mysql+pymysql://idat:idat123@127.0.0.1:3306/tienda")

# Mostrar los proveedores disponibles
proveedores = pd.read_sql("SELECT id, nombre FROM proveedores ORDER BY id", conexion)
print(proveedores.to_string(index=False))

proveedor_id = int(input("ID del proveedor: "))

# Consulta que une las 3 tablas y filtra por proveedor
consulta = """
    SELECT v.fecha, pr.nombre AS proveedor, p.nombre AS producto,
           v.cantidad, v.precio_unitario, v.total
    FROM ventas v
    JOIN productos p ON p.id = v.producto_id
    JOIN proveedores pr ON pr.id = p.proveedor_id
    WHERE pr.id = %(proveedor_id)s
    ORDER BY v.fecha
"""
reporte = pd.read_sql(consulta, conexion, params={"proveedor_id": proveedor_id})

print(reporte)
print("Cantidad de ventas:", len(reporte))
print("Total vendido: S/", round(reporte["total"].sum(), 2))

reporte.to_excel(carpeta / "out" / f"reporte_proveedor_{proveedor_id}.xlsx", index=False)
