# Agua y saneamiento

> Rama de trabajo: `necesidades-basicas/agua`. Nivel A (supervivencia). Estado: **en análisis**.

## 1. Definición y alcance
- **Dentro:** agua potable de la red pública que llega a la vivienda habitual, y su saneamiento (alcantarillado y depuración).
- **Fuera, por ahora:** agua embotellada y camiones cisterna. Se asume que toda solución de habitabilidad está conectada a la red pública.
- **Forma de provisión:** un **volumen gratuito por persona** que vive en una vivienda; el consumo por encima se cobra.
- **Casos fuera de la red** (personas sin hogar, infravivienda): pendientes de una vía aparte, ver [`asignacion-y-fraude-de-padron.md`](asignacion-y-fraude-de-padron.md) §6.

## 2. Cantidad por persona
Punto de partida (de la [visión general](../README.md), a verificar): 15–20 L/día por persona para beber, cocinar e higiene básica (Sphere 15 L; OMS 20 L), más saneamiento (alcantarillado y depuración).

Registro completo y estado de verificación en [`fuentes.md`](fuentes.md).

| Dato | Valor | Fuente | Verificada |
|---|---|---|---|
| Mínimo de supervivencia, según Gleick (1996) | 50 L/día = 5 beber + 20 saneamiento + 15 baño + 10 cocina | F1 Gleick 1996 | Sí |
| Beber (supervivencia, clima moderado) | 2–5 L/día | F1 Gleick 1996 | Sí |
| Acceso inadecuado / básico / intermedio / óptimo | 5 / 20 / 50 / 100+ L/día | F4 OMS (infografía, 2.ª ed.) | Sí (infografía) |
| Consumo humanitario habitual | 15–20 L/día, con evidencia de baja calidad | F2 UKHSA | Sí |
| Consumo medio de los hogares en España | 128 L/día por habitante (2024) | F3 INE | Sí |
| Coste unitario del agua en España | 2,02 €/m³ (suministro 1,09 + saneamiento 0,93; 2024) | F3 INE | Sí |
| Sphere 15 L/día; EFSA 2,0/2,5 L de agua total; ONU 50–100 L/día | — | S1, S2, S3 | No (secundarias) |

**Hallazgo:** no existe una cifra científica cerrada del mínimo. El propio resumen de UKHSA concluye que 15–20 L/día «no está basado en evidencia de buena calidad». El techo gratuito es, por tanto, una **decisión normativa** que hay que justificar, no un dato.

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
