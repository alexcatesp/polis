# Agua y saneamiento

> Rama de trabajo: `necesidades-basicas/agua`. Nivel A (supervivencia). Estado: **en análisis**.

## 1. Definición y alcance
- **Dentro:** agua potable de la red pública que llega a la vivienda habitual, y su saneamiento (alcantarillado y depuración).
- **Fuera, por ahora:** agua embotellada y camiones cisterna. Se asume que toda solución de habitabilidad está conectada a la red pública.
- **Forma de provisión:** un **volumen gratuito por persona** que vive en una vivienda; el consumo por encima se cobra.
- **Casos fuera de la red** (personas sin hogar, infravivienda): pendientes de una vía aparte, ver [`asignacion-y-fraude-de-padron.md`](asignacion-y-fraude-de-padron.md) §6.

## 2. Cantidad por persona
Punto de partida (de la [visión general](../README.md), a verificar): 15–20 L/día por persona para beber, cocinar e higiene básica (Sphere 15 L; OMS 20 L), más saneamiento (alcantarillado y depuración).

Cada cifra va con su cita literal verificada en [`citas.md`](citas.md) (identificadores **[C..]**); el registro y los límites, en [`fuentes.md`](fuentes.md).

| L/persona/día | Qué dice la fuente | Citas |
|---|---|---|
| 2,7–5,3 | Mínimo para **beber** según sexo, clima y actividad (OMS 2020) | [C02] [C03] [C04] |
| 7,5 | «Mínimo absoluto» de corta duración (OMS 2003, OMS 2020, Sphere 2018) | [C11] [C07] [C16] |
| 15 | Mínimo de Sphere: «práctica establecida», «nunca un máximo» | [C15] [C16] |
| 20 | «Often sufficient» para beber, cocinar, higiene de alimentos y manos y cara, **pero no otras prácticas de higiene** (OMS 2020) | [C01] |
| **50** | Sphere: en un contexto **urbano de renta media**, «may be the minimum acceptable amount to maintain health and dignity». Gleick 1996 propone también 50 | [C16] [C25] |
| 100 o más | Acceso óptimo: baño y colada en casa y limpieza del hogar quedan cubiertos (OMS 2020) | [C05] [C06] |
| 20–25 | ONU (Ficha 35): mínimo que sigue planteando problemas sanitarios | [C35] [C43] |
| 50–100 | ONU: «most basic needs are met and few health concerns arise» (la Ficha 35 lo atribuye a la OMS); los Estados deben tratar de suministrar al menos 50–100 L | [C35] [C43] |
| 25 / 42 / 50 | Caso Mazibuko (Sudáfrica): 25 L gratuitos por persona y día; Tribunal Superior, 50 L; Apelación, 42 L; Constitucional: 25 L «razonable» | [C39] [C40] [C41] [C42] |
| 100 (dotación) | RD 3/2023, art. 9: dotación neta o de consumo medio **mínima objetivo** de la zona de abastecimiento (no es un derecho individual gratuito) | [C52] |
| 2,0–2,5 (agua total) | EFSA: adultos, con agua de bebidas y alimentos; la AESAN reproduce estos valores | [C44] [C45] [C48] [C49] |
| 128 | Consumo medio de los hogares en España, 2024 (INE) | [C30] |
| 2,02 €/m³ | Coste unitario del agua en España, 2024: suministro 1,09 + saneamiento 0,93 (INE) | [C32] [C34] |
| 121 L y 2,23 €/m³ (sin IVA) | DAQUAS 2025 (cobertura del 75 % de la población): **distintos** de los del INE; no se mezclan | [C57] [C56] [C58] |

**Hallazgo:** no existe una cifra científica cerrada del mínimo. La OMS reconoce que no hay evidencia empírica suficiente para definirlo para cocinar e higiene [C01]; De Buck (2015) califica la evidencia de «very low» [C20] y UKHSA no encontró evidencia concluyente [C22]. El techo gratuito es, por tanto, una **decisión normativa** que hay que justificar, no un dato. Interpretación propia (no es cita): los 20 L/día no cubren ducha ni lavadora, y Sphere apunta a 50 L/día para un contexto urbano de renta media. Ver [`fuentes.md`](fuentes.md) §3.

**Decisión pendiente:** qué techo gratuito se adopta (20, 50 o 100 L/día). Con el coste unitario del INE (2,02 €/m³), el coste máximo es de ~15, ~37 o ~74 € por persona y año.

## 3. Demanda agregada
_Por ciudad y por país, según población y tramos de edad._

## 4. Competencias y marco legal
_Quién tiene la competencia hoy (municipio, comunidad autónoma, Estado) y qué norma la regula. Ver [`docs/competencias.md`](../../docs/competencias.md)._

## 5. Situación actual
_Quién lo provee hoy, con qué cobertura, a qué precio y con qué problemas._

## 6. Modelo de provisión pública en especie
Un bloque de consumo gratuito por vivienda habitual, calculado por persona, y tarifa progresiva por encima. El reto principal es el **fraude de padrón** (empadronados que no viven allí): se analiza en [`asignacion-y-fraude-de-padron.md`](asignacion-y-fraude-de-padron.md).

Conclusiones provisionales:
- El fraude solo cuesta si el techo inflado se consume, y el coste máximo por empadronado fantasma es de decenas de euros al año.
- El error que más importa en una política de supervivencia es la **exclusión** (hogares con más gente de la empadronada), no la inclusión indebida.
- Propuesta: opción D (híbrida), con control por consumo proporcionado y vía de ampliación.

Precedente de Johannesburgo (caso Mazibuko): ver [`precedente-johannesburgo.md`](precedente-johannesburgo.md). Allí el agua básica es una cantidad pequeña, asignada por hogar con un tamaño supuesto y focalizada mediante un registro de indigentes, con una cifra que los tribunales discutieron (25, 42 y 50 L).

## 7. Coste (orden de magnitud)
Análisis en [`justificacion-economica.md`](justificacion-economica.md). Resumen provisional: coste fiscal máximo de ~708 / ~1.770 / ~3.539 M€ al año para 20 / 50 / 100 L/día y 48 M de personas, que equivale a trasladar al sector público una parte de lo que los hogares ya pagan (~39 % con 50 L/día). La justificación sanitaria está **por comprobar**.

Financiación con tarifa por bloques (el bloque gratuito se paga con un precio más alto por encima): [`financiacion-tarifa-por-bloques.md`](financiacion-tarifa-por-bloques.md). Con 20 L/día se autofinancia con holgura; con 50 L/día solo si la demanda es muy poco sensible al precio (elasticidad ≈ –0,1); con 100 L/día no. Estimación con supuestos sin verificar.

## 8. Riesgos y objeciones

## 9. Fuentes
| Fuente | Enlace | Fecha de consulta |
|---|---|---|

## 10. Preguntas abiertas
1. ¿Qué techo gratuito: 20, 50 o 100 L/día por persona?
2. ¿Se incluye el saneamiento en la gratuidad, o solo el suministro?
3. ¿Qué hacemos con las personas sin conexión formal a la red?
4. ¿Es aceptable usar el consumo como señal de control, con las garantías de protección de datos?
5. ¿Se justifica el coste por los costes sanitarios evitados, por derechos y equidad, o conviene focalizar o financiar con subsidio cruzado?
