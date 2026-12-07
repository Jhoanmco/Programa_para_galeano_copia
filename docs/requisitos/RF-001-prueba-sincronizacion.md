# RF-001: Módulo de Gestión de Usuarios y Roles

## Descripción
El sistema debe permitir el registro, autenticación y asignación de roles (Administrador, Coordinador y Usuario) dentro de la carpeta `Proyecto/`.

## Componentes involucrados
- **Servicio de Autenticación:** validación de credenciales y generación de tokens de sesión.
- **Control de Acceso (RBAC):** verificación de permisos por ruta y módulo.
- **Base de Datos:** tabla de usuarios, roles y auditoría de accesos.

## Criterios de aceptación
1. Permitir iniciar sesión con correo institucional y contraseña encriptada.
2. Restringir las rutas administrativas únicamente al rol Administrador.
3. Registrar la fecha y hora del último acceso de cada usuario.
4. Permitir cerrar sesión invalidando el token activo.

