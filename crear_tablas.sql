-- Crear base de datos
CREATE DATABASE IF NOT EXISTS supermercado_db;
USE supermercado_db;

-- Tabla de cargos
CREATE TABLE empleados_cargo (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100),
    descripcion TEXT,
    salario_base DECIMAL(10, 2) DEFAULT 0
);

-- Tabla de empleados
CREATE TABLE empleados_empleado (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100),
    apellido VARCHAR(100),
    cedula VARCHAR(20),
    email VARCHAR(254),
    telefono VARCHAR(20),
    fecha_contratacion DATE,
    cargo_id INT,
    activo BOOLEAN DEFAULT TRUE,
    FOREIGN KEY (cargo_id) REFERENCES empleados_cargo(id)
);

-- Insertar cargos de ejemplo
INSERT INTO empleados_cargo (nombre, descripcion, salario_base) VALUES
('Gerente', 'Gerente general', 5000),
('Cajero', 'Atención en caja', 1200),
('Reponedor', 'Reponer productos', 1000),
('Supervisor', 'Supervisar operaciones', 2500);

-- Insertar empleados de ejemplo
INSERT INTO empleados_empleado (nombre, apellido, cedula, email, telefono, fecha_contratacion, cargo_id, activo) VALUES
('Carlos', 'Rodríguez', '1234567890', 'carlos@super.com', '3001234567', '2023-01-15', 1, TRUE),
('Ana', 'Martínez', '2345678901', 'ana@super.com', '3002345678', '2023-02-10', 2, TRUE),
('Luis', 'Fernández', '3456789012', 'luis@super.com', '3003456789', '2023-03-05', 2, TRUE),
('Juan', 'Pérez', '4567890123', 'juan@super.com', '3004567890', '2023-04-01', 3, TRUE),
('María', 'González', '5678901234', 'maria@super.com', '3005678901', '2023-05-10', 4, TRUE);

