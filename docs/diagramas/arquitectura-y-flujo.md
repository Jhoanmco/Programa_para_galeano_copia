# Diagrama de arquitectura - Camino Tactil

Descripción breve: Flujo de CI/CD, contenedor Docker y Nginx, despliegue en Render y Docker Compose, autenticación con Supabase, control de acceso RBAC, funciones Edge y base de datos de progreso y aulas.

```mermaid
flowchart TD
    subgraph CI_CD["GitHub Actions CI/CD"]
        Lint["Lint y tipos"]
        Test["Pruebas Vitest"]
        Build["Build Vite"]
        Publish["Publicar imagen en GHCR"]
    end
    subgraph Registro["Registro de contenedor"]
        GHCR["ghcr.io / Docker Hub"]
    end
    subgraph Despliegue["Despliegue"]
        Render["Render Blueprint / Web service"]
        Compose["Docker Compose local"]
    end
    subgraph Contenedor["Contenedor de aplicacion"]
        NodeBuild["Build stage: node:22-alpine"]
        Nginx["Production stage: nginx:alpine"]
        Puerto["Puerto 10000 / envsubst"]
    end
    subgraph Cliente["Cliente / Navegador"]
        Web["Aplicacion web (localhost:3000 o Render)"]
        LocalStorage["Almacenamiento local (modo offline)"]
    end
    subgraph Auth["Autenticacion Supabase"]
        Login["Inicio de sesion"]
        Token["Generacion de token de sesion"]
        Perfil["Tabla perfiles y roles"]
    end
    subgraph RBAC["Control de acceso RBAC"]
        Verificar["Verificacion de rol y permisos"]
        Docente["Ruta docente"]
        Acompanante["Ruta acompanante"]
        Estudiante["Ruta estudiante"]
        Denegado["Respuesta 403"]
    end
    subgraph Funciones["Funciones Edge Supabase"]
        StudentLogin["Funcion student-login (PIN)"]
        ClassroomAdmin["Funcion classroom-admin"]
    end
    subgraph BaseDatos["Base de datos Supabase"]
        Usuarios["('Tabla usuarios / perfiles')"]
        Roles["('Tabla roles')"]
        Aulas["('Tabla aulas')"]
        Progreso["('Tabla progreso estudiantes')"]
        PIN["('Tabla PIN aula')"]
        Auditoria["('Tabla auditoria de accesos')"]
    end

    Lint --> Test
    Test --> Build
    Build --> Publish
    Publish --> GHCR
    GHCR --> Despliegue
    Despliegue --> Contenedor
    Contenedor --> Cliente
    Cliente --> Auth
    Auth --> Token
    Token --> RBAC
    RBAC --> Verificar
    Verificar --> Docente
    Verificar --> Acompanante
    Verificar --> Estudiante
    Verificar --> Denegado
    Estudiante --> StudentLogin
    Docente --> ClassroomAdmin
    StudentLogin --> BaseDatos
    ClassroomAdmin --> BaseDatos
    RBAC --> BaseDatos
    Auth --> BaseDatos
    Cliente --> LocalStorage
    Puerto --> Compose
    Puerto --> Render
    NodeBuild --> Nginx
    Nginx --> Puerto
```
