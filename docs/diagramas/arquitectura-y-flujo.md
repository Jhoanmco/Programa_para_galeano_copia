# Diagrama de arquitectura - Gestión de usuarios, roles y aulas

Descripción breve: Flujo de registro, autenticación, control de acceso RBAC, gestión de aulas, progreso de estudiantes, funciones Edge y sincronización con Supabase.

```mermaid
flowchart TD
    subgraph Usuario
        A["Registro usuario"]
    end
    subgraph Auth
        B["Inicio sesion"]
        C["Validacion credenciales"]
        D["Generacion token sesion"]
        R["Registrar ultimo acceso"]
    end
    subgraph Logout
        F["Cierre sesion"]
        G["Invalidar token activo"]
    end
    subgraph RBAC
        H["Verificacion rol permisos"]
        L["Ruta administrativa"]
        M["Ruta coordinador"]
        N["Ruta usuario"]
        P["Respuesta 403"]
    end
    subgraph DB
        I["Tabla usuarios"]
        J["Tabla roles"]
        K["Tabla auditoria de accesos"]
        Q["Ultimo acceso por usuario"]
        U["Tabla aulas"]
        S["Tabla progreso estudiantes"]
        PIN["Tabla PIN aula"]
    end
    subgraph Funciones
        SF["Funcion student login"]
        CA["Funcion classroom admin"]
    end
    subgraph Rutas
        O["Acceso a ruta"]
    end
    A --> I
    A --> J
    B --> C
    C --> D
    C --> R
    D --> H
    F --> G
    G --> D
    H --> L
    H --> M
    H --> N
    H --> P
    K --> Q
    L --> O
    M --> O
    N --> O
    O --> K
    P --> K
    R --> K
    R --> Q
    U --> S
    S --> PIN
    SF --> DB
    CA --> DB
```
