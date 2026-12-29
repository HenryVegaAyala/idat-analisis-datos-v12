SET NAMES utf8mb4;
USE tienda;

-- proveedores 1 --- N productos 1 --- N ventas

CREATE TABLE proveedores (
    id       INT AUTO_INCREMENT PRIMARY KEY,
    nombre   VARCHAR(100) NOT NULL UNIQUE,
    ruc      CHAR(11)     NOT NULL UNIQUE,
    ciudad   VARCHAR(50)  NOT NULL
);

CREATE TABLE productos (
    id           INT AUTO_INCREMENT PRIMARY KEY,
    nombre       VARCHAR(100)   NOT NULL,
    categoria    VARCHAR(50)    NOT NULL,
    precio       DECIMAL(10, 2) NOT NULL,
    proveedor_id INT            NOT NULL,
    FOREIGN KEY (proveedor_id) REFERENCES proveedores (id)
);

CREATE TABLE ventas (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    fecha           DATE           NOT NULL,
    producto_id     INT            NOT NULL,
    cantidad        INT            NOT NULL,
    precio_unitario DECIMAL(10, 2) NOT NULL,
    total           DECIMAL(12, 2) AS (cantidad * precio_unitario) STORED,
    INDEX idx_ventas_fecha (fecha),
    FOREIGN KEY (producto_id) REFERENCES productos (id)
);
