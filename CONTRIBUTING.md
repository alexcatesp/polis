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
2. **Toda cifra o afirmación sobre una fuente lleva su cita literal** (ver [Verificación de citas](#verificación-de-citas)). Sin cita verificada no se fusiona. Lo que no es una cita (cálculos propios, interpretaciones, opiniones) se rotula como tal y se separa de lo que dicen las fuentes.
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

## Verificación de citas

El objetivo es que no haya cifras inventadas ni mal atribuidas: cada afirmación sobre un documento se puede comprobar contra el original.

1. **Descarga el documento** en `docs/<Necesidad>/` (por ejemplo `docs/Agua/`) con un nombre estable: `<organismo>-<año>-<tema>.pdf`. **No se sube al repositorio**: está excluido porque muchas licencias (p. ej. CC BY-NC-SA de la OMS) no son compatibles con la CC0 del repositorio, y por el peso. Sí se versionan la cita, la página y la huella SHA-256 del archivo.
2. **No leas documentos enteros**: conviértelos a texto y busca los pasajes relevantes (`pdftotext`, `grep`).
3. **Registra cada cita** en `necesidades/<slug>/citas.json`: fuente (referencia completa, licencia, SHA-256), identificador, la afirmación que respalda y el **texto copiado literalmente** del original. Una cita compuesta (celdas de una tabla) es una lista de fragmentos que deben estar en la misma página.
4. **Verifica y genera** `citas.md` con `verificar_citas.py --escribir`. El script comprueba que cada cita aparece tal cual en el PDF, que la página es la indicada y que el archivo es el mismo (huella). Si una cifra no coincide, falla. Se ignoran los saltos de línea, guiones y comillas, pero no las cifras («3.2» no coincide con «32»).
5. **En los textos, cita por identificador** (p. ej. «**[C16]**») y no repitas cifras sin cita.
6. **Lo que no es cita se rotula**: cálculos propios con su fórmula, interpretaciones y supuestos de un modelo, en una sección aparte. Lo que solo se conoce por un buscador, un resumen o de memoria se marca **«sin verificar: no usar»** hasta leer el original.

El ejemplo completo está en `necesidades/agua/` (`citas.json`, `citas.md`, `fuentes.md` y `modelos/verificar_citas.py`), que se incorporará a `main` con la rama `necesidades-basicas/agua`. Requiere `pip install pymupdf`.
