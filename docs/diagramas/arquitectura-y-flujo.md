# Diagrama de arquitectura - Camino Tactil

Descripción breve: Flujo de CI/CD, contenedor Docker y Nginx, despliegue en Render y Docker Compose, autenticación con Supabase, control de acceso RBAC, funciones Edge y base de datos de progreso y aulas, integrado con la aplicación React (AppShell, CaminoContext, AuthContext, TopBar), las vistas por rol (Landing, Aula, Unidad, Docente, Evaluación y Taller), la gestión docente con modales y ClassroomManagement, la evaluación con nota docente y métricas de autonomía, los feature flags y las unidades curriculares compartidas sincronizadas mediante Supabase.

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
    subgraph Frontend["Frontend React - AppShell"]
        AppShell["AppShell - enrutamiento por ruta.vista, rol y autenticacion"]
        CaminoCtx["CaminoContext - contenido, progreso, alumnos y ajustes"]
        AuthCtx["AuthContext - sesion y perfil"]
        TopBarN["TopBar - navegacion y acceso por rol"]
        Features["config/features.ts - feature flags"]
        Landing["LandingView"]
        Aula["AulaView"]
        Unidad["UnidadView - detalle y sincronizacion de unidad"]
        Docente["DocenteView - gestion de alumnos y unidades"]
        Evaluacion["EvaluacionView - nota docente y autonomia"]
        Taller["TallerView"]
        ModalsN["Modals - AlumnoDetalle, Confirmar, UnidadEditar, Perfil y Ajustes"]
        ClassroomMgmt["ClassroomManagement"]
    end
    subgraph Auth["Autenticacion Supabase"]
        Login["Inicio de sesion"]
        Token["Generacion de token de sesion"]
        Perfil["Tabla perfiles y roles"]
    end
    subgraph RBAC["Control de acceso RBAC"]
        Verificar["Verificacion de rol y permisos"]
        DocenteRuta["Ruta docente"]
        Acompanante["Ruta acompanante"]
        Estudiante["Ruta estudiante"]
        Denegado["Respuesta 403"]
    end
    subgraph Funciones["Funciones Edge Supabase"]
        StudentLogin["Funcion student-login (PIN)"]
        ClassroomAdmin["Funcion classroom-admin"]
    end
    subgraph Curriculum["Curriculo compartido"]
        SharedUnits["('Tabla unidades curriculares compartidas')"]
        ContenidoSync["Contenido sincronizado - guardarContenido"]
        NotaCloud["guardarNotaAlumnoCloud - notaDocente por alumno"]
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
    Cliente --> Web
    Web --> AppShell
    AppShell --> AuthCtx
    AppShell --> CaminoCtx
    AppShell --> TopBarN
    AppShell --> Features
    AppShell --> Landing
    AppShell --> Aula
    AppShell --> Unidad
    AppShell --> Docente
    AppShell --> Evaluacion
    AppShell --> Taller
    Docente --> ModalsN
    Docente --> ClassroomMgmt
    Docente --> ContenidoSync
    Evaluacion --> NotaCloud
    Unidad --> CaminoCtx
    CaminoCtx --> ContenidoSync
    ContenidoSync --> SharedUnits
    NotaCloud --> Progreso
    Features --> Docente
    Features --> Evaluacion
    Features --> Taller
    Cliente --> Auth
    Auth --> Token
    Token --> RBAC
    RBAC --> Verificar
    Verificar --> DocenteRuta
    Verificar --> Acompanante
    Verificar --> Estudiante
    Verificar --> Denegado
    DocenteRuta --> Docente
    Estudiante --> StudentLogin
    Docente --> ClassroomAdmin
    StudentLogin --> BaseDatos
    ClassroomAdmin --> BaseDatos
    RBAC --> BaseDatos
    Auth --> BaseDatos
    SharedUnits --> BaseDatos
    Cliente --> LocalStorage
    CaminoCtx --> LocalStorage
    Puerto --> Compose
    Puerto --> Render
    NodeBuild --> Nginx
    Nginx --> Puerto
```
