# Financiar el bloque gratuito con una tarifa por bloques

> Borrador v0 (30/11/2026). Rama `necesidades-basicas/agua`. Modelo reproducible en [`modelos/modelo_bloques.py`](modelos/modelo_bloques.py). **Es una estimación con supuestos que no están verificados** (§3); los resultados indican órdenes de magnitud y qué parámetros mandan.

## 1. La idea

El tramo básico (hasta B litros por persona y día) se garantiza al hogar sin coste. Todo lo que se consume por encima se cobra a un precio más alto (una tarifa por bloques crecientes o un tributo adicional). Con lo recaudado se paga el tramo básico a las empresas del agua, sin aumentar el gasto público neto. Es el esquema de tarifa *lifeline* que propone Gleick (1996, [`fuentes.md`](fuentes.md) F1).

Interpretación que he usado: el hogar **no paga nada** por el tramo básico, y el sistema (empresas más Estado) mantiene los **mismos ingresos que hoy**. Si «a precio de coste» significa que el hogar paga un precio reducido por el tramo básico, la necesidad de recaudación baja y los resultados de abajo serían un límite superior.

## 2. Resultado principal

Precio marginal necesario por encima del bloque, en €/m³ (hoy: 2,02 €/m³ de media), para recaudar lo mismo que ahora. Consumo repartido con coeficiente de variación 0,5. «–» indica que no hay solución: con ese precio, el consumo por encima del bloque se hunde y la recaudación nunca alcanza.

| Bloque gratuito | Elasticidad 0 | –0,1 | –0,2 | –0,3 | –0,5 |
|---|---|---|---|---|---|
| 20 L/día | 2,39 | 2,45 | 2,52 | 2,63 | 3,11 |
| 30 L/día | 2,64 | 2,75 | 2,90 | 3,15 | – |
| 40 L/día | 2,94 | 3,13 | 3,44 | 4,02 | – |
| **50 L/día** | **3,30** | **3,64** | **4,24** | **5,78** | – |
| 60 L/día | 3,75 | 4,31 | 5,52 | 12,28 | – |
| 80 L/día | 4,98 | 6,51 | 12,63 | – | – |

Lecturas:

1. **Un bloque de 20 L/día se financia con holgura**: el precio por encima sube entre un 18 y un 54 % aunque la demanda sea sensible.
2. **Un bloque de 50 L/día solo es viable si la demanda es poco sensible al precio**: con elasticidad –0,1 el precio sube un 80 % (a 3,64 €/m³); con –0,3, un 186 % (5,78 €/m³) y el consumo medio cae un 26 %; con –0,5 no se financia.
3. **Un bloque de 100 L/día no se puede financiar así** (con elasticidad 0 ya exige 6,8 €/m³, un +236 %).
4. La razón es estructural: cuanto más sube el precio, más se reduce el consumo por encima del bloque, y esa base es la que paga el tramo gratuito.

### Efecto sobre las facturas (bloque de 50 L, elasticidad –0,1, p2 = 3,64 €/m³)

| Consumo (L/persona/día) | Antes (€/año) | Después (€/año) |
|---|---|---|
| 40 | 29,5 | 0 |
| 60 | 44,2 | 8,7 |
| 128 (la media) | 94,4 | 93,8 |
| 250 | 184,3 | 246,5 |
| 400 | 294,9 | 434,1 |

Quien consume la media paga prácticamente lo mismo, quien consume poco paga mucho menos, y quien consume mucho paga bastante más. Las cifras son por persona: en un hogar el bloque se multiplica por sus miembros.

## 3. Supuestos y límites (importan mucho)

| Supuesto | Estado | Efecto si es falso |
|---|---|---|
| Consumo medio 128 L/persona/día y precio medio 2,02 €/m³ | **Verificado** (INE 2024 [C30] [C32]) | — |
| Población 48 M | Redondeo; verificar con el INE | Escala lineal de los totales |
| **Distribución del consumo** lognormal con CV 0,5 | **Supuesto**: el INE solo da la media | Poco efecto hasta 50 L (CV 0,3–0,8 da precios similares); mucho a 100 L |
| **Elasticidad** entre –0,1 y –0,5 | Fuentes **secundarias** (§4) | Es el parámetro que más pesa a 50 L |
| Elasticidad constante en todo el rango de precios | Supuesto fuerte | Las estimaciones salen de cambios pequeños; extrapolarlas a +100 % o +200 % es poco fiable |
| Los costes de las empresas no bajan al caer el consumo | Supuesto conservador | Si bajan, el precio necesario es algo menor |
| Mismos precios medios para hogares y otros usuarios | Aproximación | La factura doméstica real puede diferir |
| El tramo gratuito es por persona | Diseño | Exige conocer los ocupantes (ver [`asignacion-y-fraude-de-padron.md`](asignacion-y-fraude-de-padron.md)) |
| El consumo por debajo del bloque no cambia | Simplificación | Un precio cero puede subir el consumo de quien está por debajo, y el coste |
| Sin efecto renta (el ahorro de factura no aumenta el consumo) | Simplificación | Subestima el consumo del tramo alto de los hogares con bajo gasto |

## 4. Elasticidad: qué se sabe

Fuentes **secundarias** (resultados de buscador; **no verificadas ni citables**, ver [`fuentes.md`](fuentes.md) §4, S7):

- Espey y otros (1997), metaanálisis: elasticidad media de –0,51, con 124 estimaciones de 24 artículos.
- Dalhuisen y otros (2003), *Land Economics* 79(2):292–308, metaanálisis: no he podido confirmar su cifra media.
- Sevilla, Martínez-Espiñeira (2007): –0,1 a corto plazo y –0,5 a largo plazo.
- Zaragoza, Barberán y otros (2025, versión preliminar, no citar): –0,13 con precios percibidos.
- Valencia (tarifa de bloques crecientes): –0,88 respecto al precio medio, según una fuente que resume la literatura.

Hay que leer los originales antes de apoyarse en una cifra. La horquilla –0,1 a –0,5 es razonable pero abierta.

## 5. Cuestiones jurídicas (a verificar con un jurista)

- Las **tarifas por bloques crecientes** ya existen en muchos municipios. Un recargo que no remunere el servicio sino que financie el tramo gratuito se acerca a un **tributo**, cuya creación exige ley. Un ayuntamiento no puede crear impuestos nuevos a su gusto.
- Las **tasas** no deberían superar el coste del servicio que financian, mientras que otros instrumentos (canon autonómico, tarifa como prestación patrimonial no tributaria) tienen otras reglas. Hay que identificar la figura adecuada.
- Esto refuerza lo visto en [`../../docs/competencias.md`](../../docs/competencias.md): el piloto municipal puede diseñar la tarifa, pero el recargo a escala nacional exige al Estado o a las comunidades autónomas.

## 6. Qué cambia en la decisión sobre el techo

| Techo | ¿Se autofinancia con una tarifa por bloques? |
|---|---|
| 20 L/día | **Sí**, con margen |
| 30–40 L/día | Sí, si la demanda es poco o medianamente sensible (elasticidad entre 0 y –0,3) |
| 50 L/día | **Solo con demanda muy inelástica** (≈ –0,1); en caso contrario necesita aporte público |
| 100 L/día | No |

Esto no es un argumento a favor de ningún techo, pero muestra el compromiso: cuanto más alto el mínimo gratuito, más dependiente es de un precio alto por encima y de que la gente no reduzca el consumo.

## 7. A hacer

- [ ] Conseguir la **distribución real del consumo** por hogar (INE, empresas municipales como EMASESA o Canal de Isabel II, AEAS) en lugar de la lognormal supuesta.
- [ ] Leer los originales de elasticidad (Dalhuisen 2003, Espey 1997, estudios españoles) y fijar una horquilla verificada.
- [ ] Separar consumo doméstico y no doméstico, y precios por tramo en municipios con tarifa por bloques.
- [ ] Estimar el consumo real de la **ciudad piloto** (el modelo es nacional).
- [ ] Revisión jurídica de la figura (tarifa, tasa, canon o impuesto).
- [ ] Decidir si el tramo es gratuito o «a precio de coste» y repetir el cálculo.
