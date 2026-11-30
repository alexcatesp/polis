# Asignación del agua gratuita y fraude de padrón

> Borrador v0 (30/11/2026). Las cifras son órdenes de magnitud **a verificar**. Rama: `necesidades-basicas/agua`.

## 1. El problema

El agua llega por la red a las viviendas. Se quiere que una cantidad por persona sea gratuita. Pero la unidad natural para asignarla sería el **padrón**, y el padrón tiene fraude: gente empadronada donde no vive. Si la asignación depende del número de empadronados, se podría regalar más agua de la necesaria y eso sería injusto para quien cumple.

## 2. Primer hallazgo: el agua no se reparte como el dinero

Un empadronado fantasma **no recibe nada por sí mismo**: el agua gratuita es un *techo de consumo exento*, no un volumen entregado. Solo cuesta lo que realmente se consume. Por tanto, el fraude de padrón solo tiene coste si ese techo inflado se usa:

| Caso | ¿Coste? |
|---|---|
| Vivienda vacía o casi vacía con empadronados ficticios | **No**: el contador no marca consumo |
| Hogar real que declara más personas de las que viven | Sí, hasta el techo inflado; limitado porque el consumo de un hogar es físicamente acotado |
| Uso no residencial (piscina, jardín, piso turístico, taller) con techo inflado | Sí; es el caso que más importa vigilar |

### Orden de magnitud de lo que está en juego

Los niveles de acceso de la OMS (2.ª ed., 2020; ver [`citas.md`](citas.md) [C05]) describen estos volúmenes como **típicos** («typical volumes of water used in the home»). El coste usa el coste unitario medio del INE de 2024, **2,02 €/m³** (suministro y saneamiento, ya verificado en F3), que probablemente **sobrestima** el coste marginal real porque incluye cánones, depuración y otros costes.

| Techo gratuito por persona | m³ por persona y año | Coste máximo por persona y año |
|---|---|---|
| 20 L/día (acceso básico) | 7,3 | ~15 € |
| 50 L/día (acceso intermedio) | 18,3 | ~37 € |
| 100 L/día (necesidades cubiertas) | 36,5 | ~74 € |

**Un empadronado fantasma cuesta, como máximo, entre 15 y 74 € al año** (y solo si se consume). Esto manda en el diseño: una verificación que cueste más que eso por persona no se justifica.

## 3. Segundo hallazgo: en una política de supervivencia, el error grave es el contrario

Hay dos errores posibles:

- **Error de inclusión:** dar agua gratis a quien no la necesita (el fraude). Cuesta decenas de euros por caso.
- **Error de exclusión:** dejar sin la cantidad mínima a quien sí la necesita. Aquí lo que se pierde es la necesidad de supervivencia.

Un sistema basado solo en el padrón **empeora la exclusión**: las viviendas masificadas, los realquilados y quienes no pueden empadronarse reciben un techo menor que su ocupación real. Conviene diseñar para minimizar primero la exclusión y acotar después la inclusión indebida.

## 4. Alternativas de diseño

| Opción | Cómo se asigna | Ventajas | Inconvenientes |
|---|---|---|---|
| A. Por empadronado | Techo = personas del padrón × volumen | Simple, justo en teoría | Hereda el fraude y la exclusión del padrón |
| B. Fija por vivienda | Mismo bloque para toda vivienda habitual | Muy simple, sin padrón | Sobredimensiona a los hogares pequeños y se queda corto en los grandes |
| C. Por vivienda según capacidad | Bloque según dormitorios o m² (Catastro, cédula de habitabilidad) | Difícil de falsear, no depende del padrón | Aproxima mal la ocupación real |
| D. Híbrida (propuesta) | Bloque = empadronados verificados, limitado por la capacidad de la vivienda, con tarifa progresiva por encima | Acota el fraude y el coste, y evita la exclusión con una vía de ampliación | Más piezas que gestionar |

## 5. Propuesta (opción D), en capas proporcionales

1. **Ámbito:** el derecho se vincula a un **contrato de suministro de vivienda habitual** con contador propio, no solo al padrón. Se excluyen usos turísticos, comerciales y jardines o piscinas.
2. **Techo según personas, con tope por capacidad:** personas empadronadas, limitadas por un máximo por vivienda según su capacidad (p. ej. nº de dormitorios × 2; a definir con la norma de habitabilidad).
3. **Tarifa progresiva** por encima del bloque gratuito, de modo que el sobreconsumo (el verdadero riesgo de abuso) se cobre a precio creciente.
4. **Control por consumo, con proporcionalidad:** se señalan solo las anomalías claras (p. ej. un hogar con 4 personas declaradas y un consumo cercano a cero durante meses, o un consumo muy superior a lo razonable para su tamaño) y se revisan por muestreo, no a todo el mundo. La revisión puede acabar en una comprobación del padrón por parte del ayuntamiento, que es quien lo gestiona.
5. **Declaración responsable renovable** cada año, con sanción por falsedad.
6. **Vía de ampliación para casos legítimos** (familias numerosas, realquiler, cuidados), con acreditación por servicios sociales, para evitar la exclusión.

Esto no exige limpiar todo el padrón: lo usa como punto de partida y lo contrasta con un dato objetivo (el contador).

## 5 bis. Precedente español: bloques ligados al número de residentes

- Con tarifa por bloques crecientes, tener en cuenta el número de personas del hogar es un criterio de equidad: si no, los hogares grandes pagarían precios más altos [C64].
- Málaga liga los bloques de consumo al número de residentes de la vivienda [C65]. **El documento no detalla cómo se acredita ese número**, que es justo el problema de esta ficha (padrón frente a ocupación real): hay que localizar la ordenanza fiscal de Málaga y ver qué documento se pide.

## 6. Riesgos y límites

- **Protección de datos:** cruzar consumo de agua con padrón es tratamiento de datos personales (RGPD y LOPDGDD). Hace falta base legal, finalidad clara, minimización y una evaluación de impacto. Debe revisarlo un jurista.
- **Contadores:** en edificios antiguos puede haber un único contador general. Hay que medir qué porcentaje de viviendas tiene contador individual (a verificar).
- **Personas sin hogar o sin conexión formal** (infravivienda, ocupación sin suministro regular): quedan fuera del modelo por construcción. Necesitan una vía aparte (puntos públicos de agua, duchas y servicios sociales).
- **Efecto disuasorio:** que se consulte el consumo para vigilar la residencia puede hacer que la gente se desempadrone o evite pedir ayudas. Mejor basarlo en anomalías extremas y en auditoría por muestreo.
- **Escala:** el padrón es municipal. En un modelo nacional el mismo problema se repite en cada ayuntamiento.

## 7. A verificar

- [x] Precio medio nacional del agua: 2,02 €/m³ (INE 2024). Falta el de la ciudad piloto y el coste marginal.
- [ ] Porcentaje de viviendas con contador individual.
- [x] Consumo doméstico medio en España: 128 L/habitante/día (INE 2024). Falta por tramos de hogar.
- [ ] Mecanismos legales de comprobación y baja de oficio del padrón.
- [ ] Precedentes de «mínimo vital» de agua en municipios españoles y su diseño anti-fraude.
- [ ] Encaje con RGPD/LOPDGDD del cruce consumo-padrón.
