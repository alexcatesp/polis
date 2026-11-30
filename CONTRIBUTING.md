# Cómo contribuir a Polis

Polis se trabaja **por necesidades, de forma independiente**, para que varias personas puedan aportar a la vez sin pisarse.

## Estructura

- `necesidades/README.md`: visión general, criterios y mapa de necesidades.
- `necesidades/<slug>/`: una carpeta por necesidad (`agua`, `alimentacion`, `vivienda`, `energia`, `salud`, `higiene-vestido`), todas con el mismo esquema ([`necesidades/_plantilla.md`](necesidades/_plantilla.md)).
- `docs/`: documentos transversales (p. ej. competencias).

## Ramas

- Cada necesidad se trabaja en su rama: `necesidades-basicas/<slug>` (p. ej. `necesidades-basicas/agua`).
- Otras ramas: `docs/<tema>`, `fix/<tema>`.
- `main` solo recibe cambios mediante pull request y cuando la necesidad (o una parte completa) está revisada.

## Reglas

1. **Una necesidad por pull request.** Toca solo tu carpeta `necesidades/<slug>/`. Si hace falta cambiar archivos compartidos (README, `necesidades/README.md`, `docs/`), hazlo en un PR aparte.
2. **Toda cifra lleva fuente** (enlace y fecha de consulta) y se marca como *verificada* o *a verificar*. Sin fuente no se fusiona.
3. Se distingue lo que es **dato**, lo que es **estimación** y lo que es **opinión**.
4. Español, con todas sus tildes. Cifras con sus unidades.
5. Sin datos personales.
6. Primero «qué y cuánto», después «cuánto cuesta». No se estiman costes hasta cerrar las secciones 1–6 de la plantilla.

## Flujo

```
git switch necesidades-basicas/agua
# trabajar en necesidades/agua/
git push
# abrir pull request hacia main
```
