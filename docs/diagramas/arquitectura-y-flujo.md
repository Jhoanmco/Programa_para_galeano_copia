# Diagrama de Arquitectura - RF-001

Descripción breve del flujo y componentes del módulo de gestión de usuarios y roles.

```mermaid
graph TD
    subgraph Usuario
        A[Usuario] --> B[Registro de usuario]
        B --> C[Base de Datos (usuarios, roles, auditoría)]
    end
    C --> D[Servicio de Autenticación]
    D --> E[Validación de credenciales]
    E --> F[Generación de token de sesión]
    F --> G[Control de Acceso (RBAC)]
    G --> H{Ruta solicitada}
    H -->|Administrativa| I[Verificar rol Administrador]
    I -->|Permitido| J[Acceso a ruta]
    I -->|Denegado| K[Respuesta 403]
    H -->|Usuario| L[Verificar rol Usuario]
    L -->|Permitido| J
    L -->|Denegado| K
    J --> M[Auditoría de accesos]
    M --> N[Fin]
```
