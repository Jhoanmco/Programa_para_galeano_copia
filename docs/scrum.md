# Proceso Scrum del proyecto

## Product Goal

Construir un taller interactivo que ayude a docentes a diseñar, validar y exportar láminas táctiles Braille accesibles y listas para producir.

## Roles y responsabilidades

| Rol | Responsabilidad |
|---|---|
| Product Owner | Mantiene y prioriza el Product Backlog; redacta Issues con valor, criterios de aceptación en Gherkin y contexto suficiente. Acepta el resultado funcional, pero no aprueba ni fusiona Pull Requests. |
| Scrum Master | Rota cada sprint. Convoca y facilita las ceremonias, ayuda a remover impedimentos y asegura que las actas queden en el repositorio. |
| Equipo de desarrollo | Refina y estima el trabajo, acuerda el Sprint Backlog, implementa, prueba y abre Pull Requests. |
| Revisor del código | Un integrante del mismo equipo, distinto del autor y del Product Owner, revisa y aprueba el Pull Request antes de que se fusione. |

Completar los nombres del equipo en el README cuando se acuerden. La rotación del Scrum Master se registra en el Planning de cada sprint.

## Flujo del sprint

1. **Refinamiento y estimación:** el PO presenta Issues priorizados; el equipo aclara alcance, dependencias y criterios de aceptación y estima las historias. Una historia debe cumplir el [Definition of Ready](definition-of-ready.md) antes de entrar al sprint.
2. **Sprint Planning:** el equipo acuerda un Sprint Goal y selecciona trabajo según prioridad y capacidad. Registrar el objetivo, backlog y acuerdos en el acta de Planning.
3. **Daily:** reunión de hasta 15 minutos para inspeccionar el avance hacia el Sprint Goal y adaptar el plan. Registrar cada Daily en el acta común del sprint.
4. **Trabajo y revisión:** cada Issue se desarrolla en una rama propia y se integra exclusivamente mediante Pull Request. Moverlo a revisión cuando el PR esté abierto.
5. **Sprint Review:** demostrar el incremento y comparar el resultado con el Planning. El PO recoge retroalimentación y ajusta prioridades del backlog.
6. **Retrospectiva:** acordar pocas acciones medibles para mejorar la forma de trabajar en el próximo sprint.

Las actas siguen las plantillas en `docs/sprints/plantillas/`. Archivos:

- Planning: `docs/sprints/AAAA-MM-DD-sprint-N-planning.md`
- Daily: `docs/sprints/sprint-N-dailys.md` (agregar cada reunión al final, sin reescribir las anteriores)
- Review: `docs/sprints/AAAA-MM-DD-sprint-N-review.md`
- Retrospectiva: `docs/sprints/AAAA-MM-DD-sprint-N-retrospectiva.md`

Cada acta se entrega mediante Pull Request. No completar nombres, fechas, estimaciones, decisiones ni resultados hasta que el equipo los acuerde.

## GitHub Projects

El equipo usa el [Project **Proyecto Braille**](https://github.com/users/Jhoanmco/projects/3) para el Product Backlog y el avance. Como el Project pertenece a `Jhoanmco` y el repositorio a `josephsegura-prog`, no están vinculados directamente: el PO o Scrum Master agrega manualmente al Project las Issues de este repositorio.

El tablero Kanban usa el campo `Etapa` y estos estados:

| Etapa | Significado |
|---|---|
| Backlog | Issue priorizado o pendiente de refinamiento/selección |
| Sprint Backlog | Comprometido en el sprint actual |
| In Progress | Alguien del equipo está trabajando en él |
| In Review | Tiene un Pull Request abierto y espera revisión |
| Done | Cumple el DoD y el Pull Request fue integrado |

El Project incluye los campos `Tipo`, `Prioridad`, `Story Points` y `Sprint`, además de los campos estándar `Assignees` y `Linked pull requests`. Tiene una vista de tabla y se creó una vista Board. Antes de usarla, agrupar la vista Board por `Etapa` en vez del campo estándar `Status`; también se recomienda crear vistas separadas de Product Backlog y Sprints. `Etapa` es la fuente de verdad para el flujo Scrum; no usar el campo estándar `Status` para duplicar el estado. El PO prioriza Issues y el equipo estima puntos. El Scrum Master o el PO mantiene el tablero cuando quienes contribuyen desde un fork no tengan permisos para mover tarjetas o asignar responsables.

## Issues, ramas y Pull Requests

- El PO crea un Issue por unidad de trabajo usando las plantillas del repositorio. Las historias de usuario deben incluir criterios de aceptación verificables en Gherkin.
- El equipo no empieza un Issue hasta que cumpla el DoR y haya sido seleccionado para el sprint, salvo acuerdo explícito registrado en el acta.
- Crear una rama por Issue, por ejemplo `feat/42-exportar-svg` o `fix/43-validar-distancia`.
- Abrir un Pull Request por Issue. Incluir `Closes #N`, resumen y pasos concretos para probar los criterios de aceptación.
- Solicitar aprobación a otro integrante del mismo equipo, distinto del autor y del Product Owner. No subir cambios directamente a `main`.
- Si no hay una persona disponible para una revisión independiente, registrar la excepción y las pruebas realizadas; el responsable del repositorio decide si fusiona el PR. No se debe simular una aprobación.
- Tras la integración, comprobar el DoD y mover el Issue a `Done`.
- Si una persona no es colaboradora del repositorio, trabaja desde un fork y abre el PR contra el repositorio original. No se le asigna el Issue ni se espera que mueva tarjetas; el Scrum Master o el PO registra esos cambios.

El propietario del repositorio debe configurar protección de `main` para exigir Pull Request y la revisión acordada. La documentación describe el proceso, pero GitHub debe aplicar esa protección en la configuración del repositorio.
