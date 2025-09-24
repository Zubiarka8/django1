-- Script para crear la base de datos y usuario para el proyecto Django "cine"
-- Ejecutar este script como usuario root de MySQL

-- Crear la base de datos
CREATE DATABASE IF NOT EXISTS cine_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- Crear el usuario para Django
CREATE USER IF NOT EXISTS 'arke'@'localhost' IDENTIFIED BY 'arke123';

-- Otorgar todos los privilegios sobre la base de datos al usuario
GRANT ALL PRIVILEGES ON cine_db.* TO 'cine_user'@'localhost';

-- Aplicar los cambios
FLUSH PRIVILEGES;

-- Mostrar información de confirmación
SELECT 'Base de datos cine_db creada exitosamente' AS mensaje;
SELECT 'Usuario arke creado exitosamente' AS mensaje;
SHOW DATABASES LIKE 'cine_db';
