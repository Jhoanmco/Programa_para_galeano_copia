# RF-001: Diagrama de Arquitectura - Módulo de Gestión de Usuarios y Roles

Descripción breve del flujo y componentes del módulo de gestión de usuarios y roles, incluyendo registro, autenticación con correo institucional y contraseña encriptada, control de acceso RBAC, rutas por rol y auditoría de accesos dentro de la carpeta `Proyecto/`.

```mermaid
graph TD
    subgraph Usuario
        A[Registro de usuario]
        B[Inicio de sesión con correo institucional y contraseña encriptada]
    end

    subgraph Auth
        C[Validación de credenciales]
        D[Generación de token de sesión]
    end

    subgraph RBAC
        E{Verificación de rol y permisos}
        F[Rol Administrador]
        G[Rol Coordinador]
        H[Rol Usuario]
    end

    subgraph DB
        I[(Tabla usuarios)]
        J[(Tabla roles)]
        K[(Tabla auditoría de accesos)]
        Q[(Último acceso por usuario)]
    end

    subgraph Rutas
        L[Rutas administrativas]
        M[Rutas de coordinador]
        N[Rutas de usuario]
    end

    A --> I
    A --> J
    B --> C
    C --> I
    C --> D
    D --> E
    E -->|Administrador| F
    E -->|Coordinador| G
    E -->|Usuario| H
    F --> L
    G --> M
    H --> N
    L -->|Permitido| O[Acceso a ruta]
    M -->|Permitido| O
    N -->|Permitido| O
    F -->|Denegado| P[Respuesta 403]
    G -->|Denegado| P
    H -->|Denegado| P
    O --> K
    O --> Q
```
