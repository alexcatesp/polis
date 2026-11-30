# Registro de fuentes: agua

> Consulta del 30/11/2026. Rama `necesidades-basicas/agua`.

## Cómo se garantiza que no hay invenciones

1. **Cada dato de una fuente va con su cita literal.** El texto exacto, la página y la referencia completa están en [`citas.md`](citas.md) (generado desde [`citas.json`](citas.json)). Aquí solo se resumen las citas y se enlazan con su identificador, por ejemplo **[C16]**.
2. **Comprobación automática.** [`modelos/verificar_citas.py`](modelos/verificar_citas.py) abre cada PDF original y comprueba que cada cita aparece tal cual en la página indicada, y que el archivo es el mismo (huella SHA-256). Si se cambia una cifra o se inventa una frase, el script falla. Se probó con seis alteraciones y detectó todas.
3. **Lo que no es cita se rotula.** Las deducciones y los cálculos propios van en la sección 3, y lo que solo se conoce por buscadores o de memoria, en la sección 4, marcado **«no usar»**.
4. **Los PDFs no se suben al repositorio**, solo sus citas: la OMS publica con licencia no comercial (CC BY-NC-SA) y el repositorio es CC0, y algunos pesan mucho (Sphere, 6 MB, quedaría en el historial de git para siempre). Cada persona los descarga en `docs/Agua/` con el nombre que figura en `citas.md`.

## 1. Lo que dicen las fuentes (resumen, cada punto con su cita)

### 1.1 No hay una cifra científica cerrada del mínimo

- La OMS reconoce que no hay evidencia empírica suficiente para fijar un mínimo para cocinar e higiene, y que 20 L/día «suelen bastar» para beber, cocinar, higiene de alimentos y lavado de manos y cara, pero no otras prácticas de higiene **[C01]**. No hay evidencia suficiente para un mínimo de cocina **[C09]**, y para lavarse manos y cara solo hay opinión experta coincidente **[C10]**.
- La OMS califica de «moderate» la evidencia de los mínimos para beber **[C08]**.
- La revisión sistemática de De Buck: sus estudios no tienen datos suficientes sobre una cantidad concreta de agua y el nivel de evidencia es «very low» **[C20]**, con 6 estudios retenidos de 3.630 artículos **[C19]**; piden más investigación **[C21]**.
- UKHSA: no se identificó evidencia que responda de forma concluyente **[C22]**; el mensaje de 15–20 L/día no se basa en evidencia de buena calidad **[C23]**, y una de las revisiones no pudo establecer la base de evidencia de la recomendación de Sphere **[C24]**.

### 1.2 Referencias por volumen

| L/persona/día | Qué dice la fuente | Citas |
|---|---|---|
| 2,7 – 5,3 (beber) | 3,2 hombres y 2,7 mujeres en clima templado; 4,6 con trabajo moderado a temperatura alta; 5,3 para lactantes con actividad física | **[C02] [C03] [C04]** |
| 2 – 4,5 (beber) | Rango de Gleick para beber | **[C28]** |
| 7,5 | Mínimo de la OMS 2003; «mínimo absoluto» de corta duración según la OMS 2020 y Sphere | **[C11] [C12] [C07] [C16]** |
| 15 | Mínimo de Sphere: «práctica establecida», «nunca un máximo» | **[C15] [C16]** |
| 7,5 – 15 | Desglose de Sphere: ingesta 2,5–3, higiene 2–6, cocina 3–6 | **[C17]** |
| 20 | «Often sufficient» para beber, cocinar, higiene de alimentos y manos y cara, **pero no otras prácticas de higiene** | **[C01]** |
| 50 | Sphere: en contexto urbano de renta media, 50 L «may be the minimum acceptable amount to maintain health and dignity» | **[C16]** |
| 50 | Gleick recomienda un requerimiento básico de 50 L = 20 saneamiento + 15 baño + 10 cocina + beber | **[C25] [C26] [C27] [C28]** |
| 100 o más | Acceso óptimo: baño y colada en casa y limpieza del hogar quedan cubiertos | **[C05] [C06]** |
| 128 | Consumo medio de los hogares en España, 2024 | **[C30] [C31]** |
| 2,02 €/m³ | Coste unitario del agua en España, 2024 (suministro 1,09 + saneamiento 0,93) | **[C32] [C33] [C34]** |

Los niveles 5,3 / 20 / 50 / 100 de la OMS (Tabla 11) se presentan como «typical volumes of water used in the home» según el nivel de acceso **[C05]**; en la edición de 2003 ya aparecían **[C13]**. Sphere añade un objetivo de asequibilidad: 5 % o menos de la renta del hogar **[C18]**. Gleick propone tarifas «lifeline» **[C29]**.

## 2. Qué se ha leído de cada documento

| Fuente (clave en `citas.md`) | Lectura |
|---|---|
| `OMS2020`, 76 págs. | Pasajes concretos: resumen, Tablas 7 y 11, y el capítulo 7 (incluida la calidad de la evidencia). **No leído entero**; faltan, por ejemplo, las secciones sobre fiabilidad, continuidad y precio |
| `OMS2003`, 39 págs. | Resumen y tabla de niveles de acceso |
| `SPHERE2018`, 458 págs. | Solo el estándar de agua 2.1 (pp. 130–132 del PDF) |
| `DEBUCK2015`, 14 págs. | Resumen y resultados principales |
| `UKHSA2025`, 15 págs. | Completa |
| `GLEICK1996`, 10 págs. | Completa |
| `INE2024` | Nota de prensa completa |

## 3. Interpretaciones y cálculos propios (NO son citas)

Se separan para que no se confundan con lo que dicen las fuentes.

| Qué | Base | Tipo |
|---|---|---|
| «Los 20 L no cubren ducha ni lavadora» | Combina [C01] (20 L no cubre «other hygiene practices») con [C06] (el baño y la colada en casa se asocian al acceso óptimo) | Interpretación |
| «50 L es el candidato natural» para que la gente prospere | Se apoya en [C16] y [C25], pero la elección del techo es una decisión política, no un dato | Opinión |
| Coste máximo de 15 / 37 / 74 € por persona y año para 20 / 50 / 100 L/día | `L × 365 / 1000 × 2,02 €/m³` con [C32] | Cálculo propio |
| Coste fiscal de ~708 / ~1.770 / ~3.539 M€ | Lo anterior × 48 millones. La cifra de 48 millones la dio el usuario y **no está verificada** | Cálculo propio |
| Factura media de ~94 € por persona y año (~4.530 M€) | `128 L × 365 / 1000 × 2,02 €/m³` con [C30] y [C32]; supone el mismo precio medio para los hogares que para todos los usuarios | Cálculo propio con supuesto |
| Resultados de la tarifa por bloques | Modelo en [`modelos/modelo_bloques.py`](modelos/modelo_bloques.py), con supuestos (distribución del consumo, elasticidad) | Modelo con supuestos |

## 4. Sin verificar: no usar para decidir

Información que solo se conoce por buscadores, resúmenes o memoria. **No hay cita literal ni se ha comprobado en el original.**

| Id | Contenido | Estado |
|---|---|---|
| S2 | EFSA 2010: ingesta adecuada de agua total de 2,0 L (mujeres) y 2,5 L (hombres) | Pendiente de leer el dictamen (EFSA Journal 8(3):1459). Wiley devuelve 403 a lectores automáticos |
| S3 | ONU/OHCHR: «50 a 100 L» y 20 L como mínimo | Pendiente de leer OHCHR y la Observación General 15 del CESCR |
| S5 | España: propuesta ministerial de 2006 de 60 L/día, Medina Sidonia (3 m³ por persona y mes), ley andaluza de aguas | Pendiente de localizar la norma u ordenanza original |
| S6 | AESAN o Ministerio de Sanidad: recomendación de ingesta de agua | Pendiente de localizar el documento |
| S7 | Elasticidad-precio: Espey y otros 1997 (–0,51), Dalhuisen y otros 2003, Martínez-Espiñeira (Sevilla), Barberán y otros (Zaragoza), Valencia | Solo resultados de buscador. Pendiente de leer los originales |

## 5. Pendiente

- [ ] Leer y citar S2, S3, S5, S6 y S7.
- [ ] Estudio nacional de AEAS-AGA (tarifas y consumos) y tablas detalladas del INE, para la distribución real del consumo.
- [ ] Completar la lectura de `OMS2020` (fiabilidad, continuidad y precio) y del apartado de asequibilidad de `SPHERE2018`.
- [ ] Auditar `necesidades/README.md` y `docs/competencias.md` (en `main`): contienen cifras y normas **de memoria**, sin cita.
