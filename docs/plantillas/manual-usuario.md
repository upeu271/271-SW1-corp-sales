# Plantilla · Manual de usuario (y entrega)

> **Cómo usarla.** Copia este archivo a `proyecto/09-entrega/manual-usuario.md` en el repositorio de tu equipo y reemplaza cada texto entre `< >`. Las secciones «Para la entrega» del final te sirven para crear, en la misma carpeta, `manual-tecnico.md` y `capacitacion.md`.
> Se llena en la **semana 15**, cuando las pruebas cumplen sus criterios de salida y antes de capacitar (en OpenUP, trabajo de la categoría *Deployment*). Antes necesitas el reporte de ejecución (para documentar los defectos aceptados) y la matriz de requerimientos.
> Ejemplo lleno: [manual de usuario del Equipo Puente](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-15/proyecto/09-entrega/manual-usuario.md), con su [manual técnico](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-15/proyecto/09-entrega/manual-tecnico.md) y su [registro de capacitación e instalación](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-15/proyecto/09-entrega/capacitacion.md).

> **Título del archivo:** `# Manual de usuario · <nombre del sistema>`

| Campo | Valor |
|---|---|
| Versión del sistema | `<n.n>` (entrega del `<dd/mm/aaaa>`) |
| Redactó | `<nombre>` · revisó `<nombre>` con `<n>` usuarios reales (`<WI-xx>`) |
| Para | `<roles de usuario que lo leerán>` |

> `<Dónde están las capturas de pantalla (por ejemplo, un apéndice del informe final). Aquí se describe cada tarea con sus pasos.>`

## 1. Ingresar y salir

1. `<Dónde se abre el sistema (dispositivo, acceso directo, dirección)>`.
2. `<Cómo se ingresa y qué mensaje aparece si los datos son incorrectos>`.
3. `<Cómo se sale y qué pasa si el usuario deja el sistema sin uso>`.

## 2. `<Rol>`: `<tarea principal, con verbo>`

> Una sección **por rol y por tarea**, no por pantalla. Cada paso empieza con un verbo y nombra el botón o la opción en **negrita**.

1. En el menú, elige **`<opción>`**.
2. `<Paso con un ejemplo de dato real de prueba>`.
3. `<Qué calcula o valida el sistema por sí solo>`.
4. Pulsa **`<botón>`**. `<Qué pasa si algo no se puede (mensaje y cómo resolverlo)>`.

## 3. `<Rol>`: `<tarea>`

1. `<…>`

## 4. `<Rol>`: reportes y consultas

| Reporte | Dónde | Qué muestra |
|---|---|---|
| `<nombre>` | `<menú → opción>` | `<qué incluye y qué excluye>` |

> **Conocido (`<DF-xx>`):** `<defecto aceptado por la patrocinadora, explicado en lenguaje del usuario, con la forma de evitarlo>`.

## 5. Preguntas frecuentes

| Pregunta | Respuesta |
|---|---|
| `<pregunta real de un usuario (por ejemplo, sobre un riesgo del proyecto)>` | `<respuesta corta y accionable>` |
| `<¿Qué hago si me equivoqué en una operación ya confirmada?>` | `<…>` |
| `<¿Qué hago si olvidé mi contraseña?>` | `<…>` |

---

## Para la entrega: manual técnico (`manual-tecnico.md`)

| Sección | Qué debe decir |
|---|---|
| Requisitos | `<Servidor, red, clientes y respaldo, con los mínimos>` |
| Instalación | `<Pasos numerados; contraseñas nuevas en producción; el archivo de secretos no se sube al repositorio>` |
| Respaldo y restauración | `<Tarea, frecuencia, responsable y prueba de restauración hecha (fecha)>` |
| Ambientes | `<Desarrollo, pruebas y producción: dónde y para qué>` |

## Para la entrega: registro de instalación y capacitación (`capacitacion.md`)

| Paso de instalación | Resultado |
|---|---|
| `<Servicios activos en el servidor>` | `<✅ n de n>` |
| `<Acceso desde cada dispositivo>` | `<✅ / ❌>` |
| `<Prueba de restauración del respaldo>` | `<✅ tiempo>` |
| `<Verificación de un riesgo del registro (por ejemplo, operar sin internet)>` | `<✅ / ❌>` |

| Participante | Rol | Tarea práctica | Tiempo | ¿Sin ayuda? |
|---|---|---|---|:---:|
| `<Usuario 1 (sin nombre)>` | `<rol>` | `<tarea del manual>` | `<min s>` | `<✅ / ❌>` |

## Ejemplo del caso guía

Extracto del manual de usuario del Equipo Puente (rama `semana-15`), sección del vendedor:

> **2. Vendedor: registrar una venta**
>
> 1. En el menú, elige **Nueva venta**.
> 2. Escribe al menos 3 letras del producto (por ejemplo, `lec`) y elígelo de la lista.
> 3. Indica la **cantidad**. El subtotal y el **total** (en letra grande) se calculan solos.
> 4. Repite para cada producto. Para quitar uno, pulsa ✖ en su fila.
> 5. *(Opcional)* Si el cliente pide registrar su DNI o RUC, pulsa **Cliente** y búscalo o regístralo.
> 6. Pulsa **Confirmar venta**. Si un producto no tiene stock suficiente, verás cuál es y podrás ajustar la cantidad.

Un defecto aceptado, explicado al usuario:

> **Conocido (DF-03):** la lista de alertas se actualiza al abrir la pantalla. Si dejaste la pantalla abierta, recárgala (tecla F5) para ver las últimas alertas.

Y la capacitación, con cada persona haciendo una tarea práctica (sin publicar nombres):

| Participante | Rol | Tarea práctica | Tiempo | ¿Sin ayuda? |
|---|---|---|---|:---:|
| Vendedor 1 | VENDEDOR | Registrar una venta de 3 productos | 1 min 40 s | ✅ |
| Supervisora | SUPERVISOR | Anular una venta con motivo y ver el reporte del día | 2 min 30 s | ✅ |

## Lista de verificación

- [ ] El manual está organizado por rol y por tarea, y cada paso empieza con un verbo.
- [ ] Cada botón u opción aparece en **negrita** con el mismo nombre que tiene en la pantalla.
- [ ] Los mensajes de error que el usuario puede ver están explicados con la forma de resolverlos.
- [ ] Cada defecto aceptado del reporte de ejecución aparece como «Conocido» con su forma de evitarlo.
- [ ] Las preguntas frecuentes responden dudas reales de los usuarios (y los riesgos del proyecto que les afectan).
- [ ] Lo revisó al menos un usuario real antes de la capacitación.
- [ ] El manual técnico incluye instalación, respaldo con prueba de restauración y ambientes, sin contraseñas ni secretos.
- [ ] El registro de capacitación tiene una tarea práctica medida por persona y no publica nombres ni datos personales.
- [ ] La instalación se verificó **antes** de capacitar.
