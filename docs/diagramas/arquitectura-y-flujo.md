# Diagrama de arquitectura - Módulo de Gestión de Usuarios y Roles

Descripción breve: Flujo de registro, autenticación, gestión de token, control de acceso RBAC, registro del último acceso y cierre de sesión.

```mermaid
flowchart TD
       subgraph Usuario
           A["Registro de usuario"]
       end
       subgraph Auth
           B["Inicio de sesión (correo institucional, contraseña encriptada)"]
           C["Validación de credenciales"]
           D["Generación de token de sesión"]
           R["Registrar último acceso (fecha/hora)"]
       end
       subgraph Logout
           F["Cierre de sesión"]
           G["Invalidar token activo"]
       end
       subgraph RBAC
           H["Verificación de rol y permisos"]
           L["Ruta administrativa"]
           M["Ruta de coordinador"]
           N["Ruta de usuario"]
           P["Respuesta 403"]
       end
       subgraph DB
           I["Tabla usuarios"]
           J["Tabla roles"]
           K["Tabla auditoría de accesos"]
           Q["Último acceso por usuario"]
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
       L -->|Permitido| O
       M -->|Permitido| O
       N -->|Permitido| O
       O --> K
       P --> K
       R --> K
       R --> Q
```
