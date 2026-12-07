# Diagrama de Arquitectura - RF-001

Descripción breve del flujo y componentes del módulo de gestión de usuarios y roles, incluyendo autenticación, control de acceso RBAC y auditoría de accesos dentro de la carpeta `Proyecto/`.

```mermaid
graph TD
    subgraph Usuario["Usuario / Cliente"]
        A[Registro de usuario]
        B[Inicio de sesión]
    end

    subgraph Auth["Servicio de Autenticación"]
        C[Validación de credenciales]
        D[Generación de token de sesión]
    end

    subgraph RBAC["Control de Acceso (RBAC)"]
        E{Verificación de rol y permisos}
        F[Rol Administrador]
        G[Rol Coordinador]
        H[Rol Usuario]
    end

    subgraph DB["Base de Datos"]
        I[(Tabla usuarios)]
        J[(Tabla roles)]
        K[(Tabla auditoría de accesos)]
    end

    subgraph Rutas["Rutas del sistema - Proyecto/"]
        L[Rutas administrativas]
        M[Rutas de coordinador]
        N[Rutas de usuario]
    end

    A --> I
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
```
