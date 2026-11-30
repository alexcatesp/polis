# Registro de fuentes: agua

> Consulta del 30/11/2026. Rama `necesidades-basicas/agua`.

## Cómo se garantiza que no hay invenciones

1. **Cada dato de una fuente va con su cita literal.** El texto exacto, la página y la referencia completa están en [`citas.md`](citas.md) (generado desde [`citas.json`](citas.json)). Aquí solo se resumen las citas y se enlazan con su identificador, por ejemplo **[C16]**.
2. **Comprobación automática.** [`modelos/verificar_citas.py`](modelos/verificar_citas.py) abre cada PDF original y comprueba que cada cita aparece tal cual en la página indicada, y que el archivo es el mismo (huella SHA-256). Si se cambia una cifra o se inventa una frase, el script falla. Se probó con seis alteraciones y detectó todas. Las citas compuestas deben estar enteras en la misma página (el script rechazó dos que mezclaban páginas distintas, y se dividieron).
3. **Lo que no es cita se rotula.** Las deducciones y los cálculos propios van en la sección 3, y lo que solo se conoce por buscadores o de memoria, en la sección 4, marcado **«no usar»**.
4. **Los PDFs no se suben al repositorio**, solo sus citas: la OMS publica con licencia no comercial (CC BY-NC-SA) y el repositorio es CC0, y algunos pesan mucho (Sphere, 6 MB, quedaría en el historial de git para siempre). Cada persona los descarga en `docs/Agua/` con el nombre que figura en `citas.md`.

## 1. Lo que dicen las fuentes (resumen, cada punto con su cita)

### 1.1 No hay una cifra científica cerrada del mínimo

- La OMS reconoce que no hay evidencia empírica suficiente para fijar un mínimo para cocinar e higiene, y que 20 L/día «suelen bastar» para beber, cocinar, higiene de alimentos y lavado de manos y cara, pero no otras prácticas de higiene **[C01]**. No hay evidencia suficiente para un mínimo de cocina **[C09]**, y para lavarse manos y cara solo hay opinión experta coincidente **[C10]**.
- La OMS califica de «moderate» la evidencia de los mínimos para beber **[C08]**.
- La revisión sistemática de De Buck: sus estudios no tienen datos suficientes sobre una cantidad concreta de agua y el nivel de evidencia es «very low» **[C20]**, con 6 estudios retenidos de 3.630 artículos **[C19]**; piden más investigación **[C21]**.
- UKHSA: no se identificó evidencia que responda de forma concluyente **[C22]**; el mensaje de 15–20 L/día no se basa en evidencia de buena calidad **[C23]**, y una de las revisiones no pudo establecer la base de evidencia de la recomendación de Sphere **[C24]**.
- Esa revisión incluida (Carmichael y otros 2013), leída ahora en el original: cita los 15–20 L de Sphere y dice que no estaba claro de dónde sale la base de evidencia de esas cantidades **[C50]**.
- La ONU recuerda que sus cifras son indicativas y dependen del contexto y del grupo **[C36]**, y que el derecho al agua no da derecho a una cantidad ilimitada **[C37]**.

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
| 20–25 | ONU (Ficha 35): mínimo que sigue planteando problemas sanitarios. La Relatora Especial: 20 L es una cantidad mínima, con problemas de salud | **[C35] [C43]** |
| 50–100 | ONU: la Ficha 35 lo atribuye a la OMS («most basic needs are met and few health concerns arise»); la Relatora Especial dice que los Estados deben tratar de suministrar al menos 50 a 100 L | **[C35] [C43]** |
| 7,5–15 | ONU: provisión mínima sugerida en emergencias | **[C38]** |
| 10 | Reino Unido: mínimo por medios alternativos que deben dar las compañías ante un fallo de suministro | **[C51]** |
| 25 / 42 / 50 | Caso Mazibuko (Johannesburgo): política de 25 L gratuitos por persona y día; Tribunal Superior, 50 L; Tribunal Supremo de Apelación, 42 L; Tribunal Constitucional: 25 L «razonable» | **[C39] [C40] [C41] [C42]** |
| 100 | RD 3/2023, art. 9: dotación neta o de consumo medio **mínima objetivo** de al menos 100 L por habitante y día en la zona de abastecimiento (no es un derecho individual gratuito) | **[C52]** |
| 2,0 – 2,5 (agua **total**) | EFSA: adultos, mujeres 2,0 y hombres 2,5 L/día, con agua de bebidas y de alimentos, en condiciones moderadas. Alimentos: 20–30 % del total. La AESAN adopta los valores de EFSA | **[C44] [C45] [C46] [C47] [C48] [C49]** |
| 121 / 2,23 €/m³ | DAQUAS 2025: consumo medio de los hogares y precio medio sin IVA (1,29 abastecimiento + 0,94 saneamiento). **Distintos** de los del INE (otra fuente, año y cobertura: 75 % de la población) | **[C57] [C56] [C58]** |

Los niveles 5,3 / 20 / 50 / 100 de la OMS (Tabla 11) se presentan como «typical volumes of water used in the home» según el nivel de acceso **[C05]**; en la edición de 2003 ya aparecían **[C13]**. Sphere añade un objetivo de asequibilidad: 5 % o menos de la renta del hogar **[C18]**. Gleick propone tarifas «lifeline» **[C29]**.

### 1.3 Marco español y posición del sector

- **Derecho y mínimo vital en la ley:** la ley de aguas de Andalucía ampara el derecho humano al agua como acceso universal, domiciliario y a precio accesible de un volumen para necesidades básicas, **sin fijar la cifra** **[C54]**; remite a un reglamento las condiciones del mínimo vital **[C55]** y prevé bonificar a las personas en pobreza que lo acrediten **[C67]**.
- **Obligación local:** el RD 3/2023 obliga a la administración local a mejorar el acceso al agua de toda la población, en particular de los grupos vulnerables, incluidas las personas sin conexión a la red **[C53]**.
- **Práctica actual:** la práctica totalidad de los operadores cuenta con mecanismos de acción social **[C61]**, que son bonificaciones en la tarifa y/o fondos de solidaridad, y los beneficiarios los determinan las administraciones públicas **[C68]**. El abastecimiento lo prestan entidades públicas (35 %), empresas privadas (33 %), mixtas (22 %) y servicios municipales (10 %) **[C60]**. DAQUAS afirma que las tarifas siguen sin cubrir los costes **[C59]**. La factura del agua es el 0,84 % del presupuesto familiar **[C56]**.
- **Posición del sector contra un mínimo gratuito universal:** el informe de AEAS, AGA y ECODES (2016) recomienda que el agua sea asequible, no gratuita, y que no haya un mínimo de consumo gratuito **[C62]**. Razona que un «mínimo esencial» gratuito no supone por sí mismo una mejora generalizada y que, de usarse, debería dirigirse a hogares con necesidad financiera extrema y justificada **[C63]**. Hay que leerlo sabiendo que lo firman asociaciones de operadores.
- **Tarifa por bloques y tamaño del hogar:** con bloques crecientes, tener en cuenta el número de personas del hogar es un criterio de equidad, porque si no los hogares grandes pagarían precios más altos **[C64]**. Málaga liga los bloques de consumo al número de residentes de la vivienda **[C65]**. El documento no detalla cómo se acredita ese número.
- **Asequibilidad:** Sphere propone 5 % o menos de la renta **[C18]**; AEAS cita que la ONU recomienda no pasar del 3 % **[C66]**, atribución que no se ha leído en el original.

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
| `OHCHR2010` (Ficha 35, 61 págs.) | Pasajes sobre cantidad de agua, emergencias y el caso Mazibuko. No leída entera |
| `OHCHR2012` (FAQ, 2 págs.) | Completa |
| `EFSA2010` (48 págs.) | Resumen, conclusiones y la definición de agua total. No leída entera |
| `AESAN2019` (26 págs.) | Solo el pasaje sobre macronutrientes y la Tabla 5 (agua). El resto del informe trata minerales y vitaminas |
| `CARMICHAEL2013` (5 págs.) | Los pasajes sobre Sphere y el Reino Unido |
| `RD3_2023` (92 págs.) | Artículos 9 y 11. No leído entero |
| `LEY9_2010` (83 págs.) | Solo la disposición adicional decimosexta |
| `DAQUAS2025` (11 págs.) y `DAQUAS2025F` (2 págs.) | Precio, consumo, gestión y mecanismos de acción social. No leído entero |
| `AEAS2016` (32 págs.) | Recomendaciones, puntos 4–10 y el caso de Málaga. No leído entero |
| `SCA2009` (37 págs.) | Sentencia del Tribunal Supremo de Apelación de Sudáfrica (caso Mazibuko): resumen, §§ 18–21, 31–37, 41–43, 46–47. No leída entera. **La sentencia del Tribunal Constitucional no se ha leído** |

Descargados pero **sin leer**: `aeas-2019-financiacion-infraestructuras-ciclo-urbano-agua.pdf` (65 págs.), `aeas-2020-necesidades-inversion-renovacion-ciclo-urbano-agua.pdf` (133 págs.) y `resp-2022-inr-minerales-vitaminas.pdf` (carta sobre minerales y vitaminas, ajena al agua).

## 3. Interpretaciones y cálculos propios (NO son citas)

Se separan para que no se confundan con lo que dicen las fuentes.

| Qué | Base | Tipo |
|---|---|---|
| «Los 20 L no cubren ducha ni lavadora» | Combina [C01] (20 L no cubre «other hygiene practices») con [C06] (el baño y la colada en casa se asocian al acceso óptimo) | Interpretación |
| «50 L es el candidato natural» para que la gente prospere | Se apoya en [C16] y [C25], pero la elección del techo es una decisión política, no un dato | Opinión |
| Coste máximo de 15 / 37 / 74 € por persona y año para 20 / 50 / 100 L/día | `L × 365 / 1000 × 2,02 €/m³` con [C32] | Cálculo propio |
| Coste fiscal de ~708 / ~1.770 / ~3.539 M€ | Lo anterior × 48 millones. La cifra de 48 millones la dio el usuario y **no está verificada** | Cálculo propio |
| Factura media de ~94 € por persona y año (~4.530 M€) | `128 L × 365 / 1000 × 2,02 €/m³` con [C30] y [C32]; supone el mismo precio medio para los hogares que para todos los usuarios | Cálculo propio con supuesto |
| El «50–100 L» de la ONU no es una cifra que se haya leído en un documento de la OMS | La Ficha 35 la atribuye a la OMS [C35], pero en los textos de la OMS leídos (2003, 2020) aparecen volúmenes típicos por nivel de acceso [C05] [C13], no esa recomendación | Interpretación |
| El RD 3/2023 no impone 100 L gratuitos | Dice «dotación neta o de consumo medio, como objetivo mínimo» de la zona de abastecimiento [C52]; no habla de gratuidad | Interpretación |
| El sector (AEAS 2016) se opone a un mínimo gratuito universal, y su informe lo firman asociaciones de operadores | [C62] [C63] y la referencia de `AEAS2016` | Interpretación sobre su posible sesgo |
| Resultados de la tarifa por bloques | Modelo en [`modelos/modelo_bloques.py`](modelos/modelo_bloques.py), con supuestos (distribución del consumo, elasticidad) | Modelo con supuestos |

## 4. Sin verificar: no usar para decidir

Información que solo se conoce por buscadores, resúmenes o memoria. **No hay cita literal ni se ha comprobado en el original.**

| Id | Contenido | Estado |
|---|---|---|
| S5 | España: propuesta del Ministerio de Medio Ambiente de 2006 de garantizar 60 L/día, y el caso de Medina Sidonia (3 m³ por persona y mes, unos 100 L/día) | Pendiente de localizar la norma u ordenanza original. (La ley andaluza sí está leída: no fija ninguna cifra, ver [C54] [C55] [C67].) |
| S7 | Elasticidad-precio: Espey y otros 1997 (–0,51), Dalhuisen y otros 2003, Martínez-Espiñeira (Sevilla), Barberán y otros (Zaragoza), Valencia | Solo resultados de buscador. Pendiente de leer los originales |
| S8 | «La ONU recomienda no superar el 3 % de la renta en la factura del agua» | Solo conocido a través de AEAS [C66]; falta el informe del PNUD 2006 |
| S9 | Observación General 15 del CESCR y resolución 64/292 de la Asamblea General | No descargadas. La Ficha 35 y el FAQ ya están leídos |
| S10 | Sentencias del Tribunal Constitucional ([2009] ZACC 28) y del Tribunal Superior de Gauteng del caso Mazibuko; estrategia nacional de agua básica gratuita (DWAF); cómo se financia en Sudáfrica | Descarga bloqueada (SAFLII y DWS devuelven 403). Solo se conoce el Constitucional por la Ficha 35 [C42]. Ver [`precedente-johannesburgo.md`](precedente-johannesburgo.md) §6 |

Verificados y retirados de esta lista: la EFSA (S2), la ONU/OHCHR (S3) y la AESAN (S6). La AESAN **no da una cifra propia de agua**: reproduce la tabla de EFSA 2017 **[C48] [C49]**.

## 5. Pendiente

- [ ] Leer y citar S5, S7, S8 y S9.
- [ ] Leer los informes de AEAS de 2019 y 2020 (financiación y renovación de infraestructuras: ¿cuánto cuesta el sistema?) y el Estudio Nacional completo, para la distribución real del consumo y el reparto de las tarifas por bloques.
- [ ] Tablas detalladas del INE (consumo por tipo de usuario y comunidad).
- [ ] Completar la lectura de `OMS2020` (fiabilidad, continuidad y precio) y del apartado de asequibilidad de `SPHERE2018`.
- [ ] Auditar `necesidades/README.md` y `docs/competencias.md` (en `main`): contienen cifras y normas **de memoria**, sin cita (ver el PR de auditoría).
