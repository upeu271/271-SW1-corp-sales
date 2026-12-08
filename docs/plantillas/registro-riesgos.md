# Plantilla · Registro de riesgos

> **Cómo usarla.** El registro de riesgos se guarda como **CSV** en `proyecto/04-charter/riesgos.csv` (GitHub lo muestra como tabla y se puede abrir en una hoja de cálculo). En el caso guía la palabra *entonces* queda implícita después de la coma.
> Copia el bloque CSV de abajo, reemplaza los textos entre `< >` y agrega una fila por riesgo. Se llena en la **semana 4** y se actualiza en cada Sprint.
> Los riesgos de nivel **Alto** pasan a la sección 10 del [Project Charter](project-charter.md).
> Ejemplo lleno: [registro de riesgos del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-04/proyecto/04-charter/riesgos.csv).

## Columnas

| Columna | Qué va | Valores |
|---|---|---|
| `id` | Identificador único | `R-01`, `R-02`… |
| `riesgo` | El evento incierto y su consecuencia, en el formato **«Si _causa o evento_, (entonces) _consecuencia_»** | Texto entre comillas dobles si lleva comas |
| `categoria` | Origen del riesgo | Interesados, Alcance, Equipo, Datos, Tecnología, Seguridad, Cronograma… |
| `probabilidad` | Qué tan posible es que ocurra | 1 a 5 (escala abajo) |
| `impacto` | Cuánto afectaría a los objetivos si ocurre | 1 a 5 (escala abajo) |
| `puntaje` | `probabilidad × impacto` | 1 a 25 |
| `nivel` | Según el puntaje | Bajo, Medio, Alto |
| `respuesta` | Estrategia elegida | Evitar, Mitigar, Transferir, Aceptar |
| `accion` | Qué se hará concretamente | Texto verificable |
| `responsable` | Quién vigila el riesgo y ejecuta la acción | Un integrante |
| `estado` | Situación actual | Abierto, En seguimiento, Cerrado, Ocurrido |

## Escalas

| Valor | Probabilidad | Impacto |
|:---:|---|---|
| 1 | Muy baja: es raro que ocurra | Muy bajo: casi no se nota |
| 2 | Baja | Bajo: retraso o costo menor, se absorbe en la semana |
| 3 | Media: puede ocurrir | Medio: afecta un hito o un entregable |
| 4 | Alta: es probable que ocurra | Alto: compromete un objetivo específico |
| 5 | Muy alta: casi seguro | Muy alto: compromete el proyecto o daña a terceros |

> [!WARNING]
> Si un riesgo tiene probabilidad 5 ("casi seguro"), probablemente ya no es un riesgo sino un **problema**: inclúyelo en el plan de trabajo, no solo en el registro.

## Niveles y respuestas

| Puntaje | Nivel | Qué se hace |
|:---:|---|---|
| 1 a 5 | **Bajo** | Se acepta y se vigila en el seguimiento |
| 6 a 11 | **Medio** | Respuesta planificada con responsable |
| 12 a 25 | **Alto** | Respuesta inmediata; aparece en la sección 10 del Charter |

| Respuesta | Idea |
|---|---|
| **Evitar** | Cambiar el plan para que el riesgo no pueda ocurrir |
| **Mitigar** | Reducir la probabilidad o el impacto con una acción concreta |
| **Transferir** | Pasar el impacto a un tercero (proveedor, garantía, contrato, seguro) |
| **Aceptar** | Asumirlo; a veces con un plan de contingencia preparado |

## Plantilla CSV

```csv
id,riesgo,categoria,probabilidad,impacto,puntaje,nivel,respuesta,accion,responsable,estado
R-01,"Si <causa o evento>, entonces <consecuencia>",<categoría>,<1-5>,<1-5>,<P×I>,<Bajo|Medio|Alto>,<Evitar|Mitigar|Transferir|Aceptar>,"<acción concreta>",<nombre>,Abierto
```

## Ejemplo del caso guía

Extracto real del [registro de riesgos del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-04/proyecto/04-charter/riesgos.csv) (7 riesgos en total):

```csv
id,riesgo,categoria,probabilidad,impacto,puntaje,nivel,respuesta,accion,responsable,estado
R-04,"Si la lista de productos llega tarde, no se puede probar con datos reales",Datos,3,3,9,Medio,Aceptar (plan de contingencia),Usar 50 productos de prueba hasta recibir la lista real,Diego,Abierto
R-05,"Si la conexión a internet del minimarket es inestable, no se pueden registrar ventas",Tecnología,3,5,15,Alto,Mitigar,"Verificar la conexión en la semana 7; plan B: servidor en la red local del minimarket",Carla,Abierto
R-06,"Si se exponen los datos personales de los clientes, se afecta su privacidad y la reputación del negocio",Seguridad,2,5,10,Medio,Evitar,Cumplir RNF-07 y RF-10; no usar datos reales en pruebas,Elena,Abierto
```

Fíjate en tres cosas: R-05 nace de un **supuesto** del enunciado del trabajo ("conexión a internet estable"); R-06 tiene impacto máximo pero probabilidad baja, y el equipo eligió **Evitar**; y R-04 se **acepta** con un plan de contingencia.

> [!TIP]
> En la [explicación interactiva de la semana 4](https://upeu271.github.io/271-SW1-corp-sales/interactivo/semana-04/) puedes mover estos riesgos en una matriz 5 × 5, ver cómo cambia su nivel y probar tus propios riesgos.

## Lista de verificación

- [ ] Hay al menos seis riesgos, de al menos cuatro categorías distintas.
- [ ] Cada riesgo está redactado como «Si…, entonces…» y se refiere a algo **incierto**.
- [ ] Cada supuesto importante del Charter tiene un riesgo asociado.
- [ ] `puntaje` = `probabilidad` × `impacto` y el `nivel` respeta la escala (Bajo ≤ 5, Medio 6–11, Alto ≥ 12).
- [ ] Cada riesgo tiene una respuesta, una acción verificable y un responsable.
- [ ] Los riesgos de nivel Alto aparecen en la sección 10 del Project Charter.
- [ ] El archivo se ve como tabla en GitHub (sin comas sueltas fuera de comillas).
