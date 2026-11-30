# CLAUDE.md

Polis: proyecto de reflexión y cálculo para estudiar si el Estado puede proveer las necesidades básicas de cada habitante. Empezaría en una ciudad piloto y escalaría al país. Repo público: `alexcatesp/polis`; hay página en la web personal (`web-personal-gemini3`, slug `polis`).

## Estado
Fase 1: identificar necesidades básicas y su cantidad por persona (sin costes todavía). Visión general en `necesidades/README.md`; una carpeta `necesidades/<slug>/` y una rama `necesidades-basicas/<slug>` por necesidad (agua, alimentacion, vivienda, energia, salud, higiene-vestido). Competencias y viabilidad de un piloto local en `docs/competencias.md`. Reglas de contribución en `CONTRIBUTING.md`.

Decisiones (30/11/2026): nivel A (supervivencia) primero; provisión en especie.

## Convenciones
- Idioma: español.
- Trabajo por necesidad en su rama; `main` solo por PR. Una necesidad por PR.
- Las cifras llevan su fuente y se marcan «a verificar» hasta contrastarlas con la fuente primaria.
- Tras cada cambio importante: actualizar `README.md` y este archivo, y hacer commit y push.
- Si cambia el estado del proyecto, actualizar también la entrada en la web personal (`data/projectDetails.ts` y `data/translations.ts`).
- Pendiente: imagen del proyecto (`public/images/projects/polis.webp` en la web personal).
- Licencia CC0 1.0 (`LICENSE`). `main` protegida en GitHub: solo cambios por pull request (también para el propietario).
