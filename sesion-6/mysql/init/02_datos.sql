-- Datos ficticios. RAND(semilla) hace que siempre se genere la misma data.
SET NAMES utf8mb4;
USE tienda;
SET SESSION cte_max_recursion_depth = 20000;

-- 50 proveedores
INSERT INTO proveedores (id, nombre, ruc, ciudad)
WITH RECURSIVE numeros AS (
    SELECT 1 AS n
    UNION ALL
    SELECT n + 1 FROM numeros WHERE n < 50
)
SELECT n,
       CONCAT(
           ELT(1 + (n - 1) % 10, 'Andina', 'Pacífico', 'Inca', 'Sierra', 'Costa',
               'Amazonas', 'Imperial', 'Norte', 'Sur', 'Central'),
           ' ',
           ELT(1 + (n - 1) DIV 10, 'Distribuciones', 'Importaciones', 'Comercial',
               'Suministros', 'Logística')
       ),
       CONCAT('20', LPAD(n, 9, '0')),
       ELT(1 + FLOOR(RAND(1) * 6), 'Lima', 'Arequipa', 'Trujillo', 'Cusco', 'Piura', 'Chiclayo')
FROM numeros;

-- 500 productos (10 por proveedor)
INSERT INTO productos (id, nombre, categoria, precio, proveedor_id)
WITH RECURSIVE numeros AS (
    SELECT 1 AS n
    UNION ALL
    SELECT n + 1 FROM numeros WHERE n < 500
)
SELECT n,
       CONCAT(
           ELT(1 + (n - 1) DIV 50, 'Laptop', 'Mouse', 'Teclado', 'Monitor', 'Impresora',
               'Silla', 'Escritorio', 'Cuaderno', 'Lapicero', 'Audífonos'),
           ' M-', LPAD(n, 3, '0')
       ),
       ELT(1 + (n - 1) DIV 50, 'Cómputo', 'Accesorios', 'Accesorios', 'Cómputo', 'Cómputo',
           'Muebles', 'Muebles', 'Útiles', 'Útiles', 'Accesorios'),
       -- precio base según el tipo de producto, con variación de 80% a 120%
       ROUND(ELT(1 + (n - 1) DIV 50, 2800, 60, 120, 750, 680, 420, 550, 12, 3, 150)
             * (0.8 + RAND(2) * 0.4), 2),
       1 + (n - 1) % 50
FROM numeros;

-- 10 000 ventas durante el 2026
INSERT INTO ventas (id, fecha, producto_id, cantidad, precio_unitario)
WITH RECURSIVE numeros AS (
    SELECT 1 AS n
    UNION ALL
    SELECT n + 1 FROM numeros WHERE n < 10000
)
SELECT n,
       DATE_ADD('2026-01-01', INTERVAL FLOOR(RAND(3) * 365) DAY),
       1 + FLOOR(RAND(4) * 500),
       1 + FLOOR(RAND(5) * 10),
       0
FROM numeros;

-- El precio de cada venta es el precio de su producto
UPDATE ventas v
JOIN productos p ON p.id = v.producto_id
SET v.precio_unitario = p.precio;
