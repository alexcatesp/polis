# Justificación económica del agua gratuita

> Borrador v0 (30/11/2026). Rama `necesidades-basicas/agua`. Entradas de cálculo verificadas: **INE 2024** (128 L/habitante/día [C30]; 2,02 €/m³ [C32]; ver [`citas.md`](citas.md)). Población: 48 millones (cifra redonda del usuario, a verificar con el INE). Todo lo demás está marcado.

## 1. La pregunta

Con 50 L/persona/día, el coste unitario medio (2,02 €/m³) da ~37 € por persona y año. Para 48 millones de personas son **~1.770 M€ al año**. ¿Se justifica ese gasto? En particular, ¿lo compensan los costes sanitarios evitados (deshidratación, enfermedades transmitidas por el agua)?

## 2. Qué cuesta realmente: dos cuentas distintas

### 2.1 Coste fiscal (lo que paga el sector público)

Es lo que sale del presupuesto si el Estado asume el bloque gratuito. Máximo, aplicando el precio medio a toda la población:

| Techo gratuito | m³/persona y año | €/persona y año | Total, 48 M de personas |
|---|---|---|---|
| 20 L/día | 7,3 | 14,7 | ~708 M€ |
| 50 L/día | 18,25 | 36,9 | ~1.770 M€ |
| 100 L/día | 36,5 | 73,7 | ~3.539 M€ |

Es un **máximo**: quien consume menos del bloque no genera todo ese coste, y el precio medio incluye cánones e infraestructura fija.

### 2.2 Coste de recursos (lo que la sociedad consume de más)

Aquí el cálculo es otro. La gente **ya consume** una media de 128 L/día (INE) y **ya lo paga**. Un bloque gratuito de 50 L no crea consumo nuevo: **traslada el pago de los hogares al sector público**.

| Concepto | Valor |
|---|---|
| Consumo medio actual | 46,7 m³/persona y año |
| Lo que pagaría hoy un hogar medio a precio medio | ~94 €/persona y año (~4.530 M€ en total) |
| Parte que cubriría un bloque de 50 L | ~39 % de esa factura |

Por tanto, los 1.770 M€ no son «agua nueva por valor de 1.770 M€»: son el 39 % de lo que los hogares ya pagan, que pasaría a pagarse con impuestos. El gasto real de recursos (agua captada, tratada, bombeada) solo aumenta en la medida en que el precio cero haga subir el consumo. Los costes fijos de la red no cambian.

> Cuenta aproximada: la media de 2,02 €/m³ incluye usuarios no domésticos y el INE calcula 128 L/día con volumen registrado entre población residente. La factura doméstica real puede diferir. A verificar.

## 3. ¿Lo justifican los costes sanitarios evitados?

Hay que separar la hipótesis del dato. **Aún no he consultado ninguna fuente sanitaria**, así que lo que sigue son hipótesis a comprobar.

**Hipótesis H1: casi no hay ahorro sanitario con un bloque universal.** En España el agua de red ya llega a prácticamente todos los hogares y es potable bajo control sanitario. El ahorro sanitario solo aparecería en quienes hoy restringen el consumo por no poder pagar, o a quienes se les corta el suministro. Esa población es una fracción pequeña del total, y los costes sanitarios que se evitarían serían muy inferiores a 1.770 M€. Esperaría que **el argumento «se paga solo con la sanidad» no se sostenga para un bloque universal**.

**Hipótesis H2: la deshidratación hospitalaria en España es sobre todo de personas mayores o enfermas**, y su causa no es el precio del agua, de modo que un bloque gratuito apenas la reduciría.

**Hipótesis H3: el ahorro sí podría ser relevante en un grupo concreto**: hogares vulnerables, personas con cortes de suministro y quienes restringen el agua por factura.

Estas tres hipótesis se pueden comprobar con datos públicos (§6).

## 4. Qué otros argumentos hay, además del sanitario

| Argumento | Tipo | Cómo se evalúa |
|---|---|---|
| Derecho humano al agua (ONU, 2010) | Normativo | Cita y alcance de la resolución 64/292 y de la Observación General 15 (pendiente de leer) |
| Evitar cortes de suministro y la deuda con las compañías | Social y administrativo | Número de cortes y de impagos, coste de gestionarlos |
| Simplificar la facturación (no cobrar los primeros m³) | Administrativo | Coste de lectura y facturación de los tramos pequeños |
| Equidad: el agua básica pesa más en la renta de los pobres | Distributivo | Porcentaje de renta destinado al agua por decil |
| Condición para prosperar (higiene, salud, escolarización) | Social | Estudios; difícil de cuantificar |

## 5. Maneras de reducir el coste

Un bloque gratuito universal no es la única opción. Todas son compatibles con la idea de que el Estado cubra el mínimo:

1. **Focalizar** en los hogares vulnerables. El coste es proporcional al porcentaje de población cubierta:

   | % de población cubierta | 20 L/día | 50 L/día | 100 L/día |
   |---|---|---|---|
   | 10 % | ~71 M€ | ~177 M€ | ~354 M€ |
   | 20 % | ~142 M€ | ~354 M€ | ~708 M€ |
   | 30 % | ~212 M€ | ~531 M€ | ~1.062 M€ |

   Pero la focalización introduce los problemas de verificación (padrón, ingresos) que ya hemos visto y se aleja de la idea de provisión universal.
2. **Financiar con la propia tarifa** (subsidio cruzado, la «tarifa lifeline» de Gleick 1996): bloque gratuito y precio más alto por encima. Para recaudar lo mismo con el consumo medio actual, el resto del consumo (28,5 m³/persona) tendría que subir de 2,02 a ~3,31 €/m³ (+64 %). El efecto sobre el consumo real se estima en [`financiacion-tarifa-por-bloques.md`](financiacion-tarifa-por-bloques.md): con demanda sensible al precio, esta cifra se queda corta.
3. **Bloque más pequeño** (20 L/día, ~708 M€) y ampliarlo cuando haya margen.

## 6. Datos que hay que conseguir (fuentes públicas)

- [ ] **Población residente** (INE).
- [ ] **Gasto público total y gasto sanitario público** (Ministerio de Hacienda / Sanidad), para situar los 1.770 M€ en proporción.
- [ ] **Altas hospitalarias por deshidratación o depleción de volumen** (CMBD, Ministerio de Sanidad; códigos CIE-10 E86) y su coste por episodio, desglosadas por edad.
- [ ] **Enfermedad hídrica en España**: brotes y casos de enfermedades de transmisión hídrica (Centro Nacional de Epidemiología, ISCIII) y calidad del agua de consumo (SINAC, Ministerio de Sanidad).
- [ ] **Pobreza hídrica y cortes de suministro**: hogares que restringen el consumo o sufren cortes (INE, Eurostat, AEAS, defensor del pueblo).
- [ ] **Factura doméstica media y por decil de renta** (INE, encuestas de presupuestos familiares).
- [ ] Estudios coste-beneficio de intervenciones de agua y saneamiento (OMS), **con cuidado de no extrapolar de países con baja cobertura a España**.

## 7. Conclusión provisional

1. Los 1.770 M€ son un coste **fiscal** real, pero no un coste de recursos nuevo: es el 39 % de lo que los hogares ya pagan.
2. Mi expectativa, a comprobar, es que **los costes sanitarios evitados no lo justifiquen por sí solos** en un bloque universal. La justificación será más bien de derechos, de equidad y de simplicidad, o de coste reducido mediante focalización o subsidio cruzado.
3. El agua es probablemente la necesidad **más barata** del conjunto: antes de juzgar si 1.770 M€ es mucho o poco hay que ver cuánto costarán las demás (alimentación, vivienda, energía), lo que haremos en sus ramas.

## 8. Contrapunto: precedentes y posición del sector (con citas)

Lo que dicen las fuentes leídas, que matiza el planteamiento de un bloque gratuito universal. Las citas literales están en [`citas.md`](citas.md).

- **El sector del agua urbano español se opone a un mínimo gratuito universal.** El informe de AEAS, AGA y ECODES (2016) recomienda que no haya un mínimo de consumo gratuito [C62] y razona que un «mínimo esencial» gratuito no supone por sí mismo una mejora generalizada y que, de usarse, debería dirigirse a hogares con necesidad financiera extrema y justificada [C63]. Lo firman asociaciones de operadores: tienen su propio interés.
- **La práctica actual es focalizada.** La práctica totalidad de los operadores tiene mecanismos de acción social [C61], que son bonificaciones en la tarifa y/o fondos de solidaridad, con los beneficiarios fijados por las administraciones públicas [C68]. La ley andaluza prevé bonificar el suministro mínimo vital a quien acredite pobreza o riesgo de exclusión [C67], sin fijar cifra [C54] [C55].
- **Hay un precedente judicial de agua gratuita básica.** En Johannesburgo la política era de 25 L gratuitos por persona y día [C39]; el Tribunal Superior ordenó 50 L [C40], el de Apelación 42 L [C41] y el Constitucional consideró razonable la política de 25 L [C42]. Es Sudáfrica, no España: sirve de ilustración, no de norma.
- **La ley ya fija una dotación mínima, pero para el sistema.** El RD 3/2023 pone como objetivo mínimo una dotación neta o de consumo medio de al menos 100 L por habitante y día en la zona de abastecimiento [C52]. No habla de gratuidad.
- **Las tarifas no cubren los costes**, según DAQUAS [C59], y la factura es el 0,84 % del presupuesto familiar [C56]. Esto va unido a las cifras de [`financiacion-tarifa-por-bloques.md`](financiacion-tarifa-por-bloques.md): cualquier subida o bloque gratuito se suma a un sistema que, según su asociación, ya está infrafinanciado.

**Interpretación propia (no es cita):** la alternativa a «bloque gratuito universal» que aparece en las fuentes es **focalizar la gratuidad o la bonificación en quien lo necesita**, que es lo que ya se hace. Eso baja el coste fiscal (§5.1), pero reintroduce el problema de acreditar quién es beneficiario.
