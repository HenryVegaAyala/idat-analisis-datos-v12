import pandas as pd
from sqlalchemy import create_engine

conexion = create_engine("mysql+pymysql://idat:idat123@127.0.0.1:3306/tienda")

proveedores = pd.read_sql("select id, nombre, ciudad from proveedores order by id", conexion)

proveedores.to_excel("proveedores.xlsx", index=False)

consulta = """
    select v.fecha, pr.nombre as proveedor, p.nombre as producto,
           v.cantidad, v.precio_unitario, v.total
    from ventas v
    join productos p on p.id = v.producto_id
    join proveedores pr on pr.id = p.proveedor_id
    where pr.id = %(proveedor_id)s
    order by v.fecha
"""

proveedor_id = int(input("ID del proveedor: "))

reporte = pd.read_sql(consulta, conexion, params={"proveedor_id": proveedor_id})

print(f"Cantidad de ventas: {len(reporte)}")
print(f"Total vendido: S/{round(reporte['total'].sum(), 2)}")