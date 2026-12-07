# Diagrama de arquitectura - Módulo de Gestión de Usuarios y Roles

Breve descripción: Este diagrama muestra el flujo de registro, autenticación con correo institucional y contraseña encriptada, gestión de token, control de acceso RBAC por rol, registro del último acceso y cierre de sesión que invalida el token.

```mermaid
 graph TD
     subgraph Usuario
         A[Registro de usuario] --> I[(Tabla usuarios)]
         A --> J[(Tabla roles)]
     end

     subgraph Auth
         B[Inicio de sesión (correo institucional, contraseña encriptada)] --> C[Validación de credenciales]
         C --> D[Generación de token de sesión]
         C --> R[Registrar último acceso (fecha/hora)]
     end

     subgraph Logout
         F[Cierre de sesión] --> G[Invalidar token activo]
     end

     subgraph RBAC
         H{Verificación de rol y permisos}
         H -->|Administrador| L[Ruta administrativa]
         H -->|Coordinador| M[Ruta de coordinador]
         H -->|Usuario| N[Ruta de usuario]
         H -->|Denegado| P[Respuesta 403]
     end

     subgraph DB
         I[(Tabla usuarios)]
         J[(Tabla roles)]
         K[(Tabla auditoría de accesos)]
         Q[(Último acceso por usuario)]
     end

     subgraph Rutas
         L -->|Permitido| O[Acceso a ruta]
         M -->|Permitido| O
         N -->|Permitido| O
     end

     A --> I
     A --> J
     B --> C
     C --> D
     D --> H
     H --> L
     H --> M
     H --> N
     P --> K
     O --> K
     K --> Q
     F --> G
     G --> D
     R --> K
     R --> Q
```
