# Manual técnico

| Campo | Valor |
|---|---|
| Versión | 1.0 (28/06/2027) |
| Redactó | Carla (WI-20) |
| Base | [Documento de arquitectura](../07-arquitectura/documento-arquitectura.md), decisiones DA-01 a DA-06 |

## 1. Requisitos

| Elemento | Mínimo |
|---|---|
| Servidor | Mini PC con 8 GB de RAM, 256 GB de disco, sistema operativo con Docker y Docker Compose |
| Red | Router del local; IP fija para el servidor |
| Clientes | Navegador actualizado en las PC de caja y en la tableta |
| Respaldo | Disco USB externo conectado al servidor |

## 2. Instalación (resumen)

1. Copiar la carpeta de despliegue del sistema al servidor.
2. Crear el archivo de variables de entorno a partir del ejemplo, con **contraseñas nuevas** (nunca las de prueba) — el archivo no se sube al repositorio.
3. Levantar los contenedores con Docker Compose y verificar que los cuatro estén activos (frontend, backend, base de datos y caché).
4. Crear el usuario ADMIN inicial y cambiar su contraseña en el primer ingreso.
5. Cargar las categorías y productos del minimarket (lista recibida el 30/04/2027).
6. En cada PC de caja, crear el acceso directo **Ventas** a la dirección del servidor.

## 3. Respaldo y restauración

| Tarea | Frecuencia | Responsable |
|---|---|---|
| Respaldo de la base de datos al disco USB | Diario, al cierre de caja (tarea programada) | Automático; Rosa revisa el aviso semanal |
| Prueba de restauración | Una vez al instalar (hecha el 25/06/2027) | Carla |

## 4. Ambientes

| Ambiente | Dónde | Uso |
|---|---|---|
| Desarrollo | Equipos de los Developers | Construcción de cada historia |
| Pruebas | Mini PC de pruebas del equipo | Ejecución del plan de pruebas (semana 15) |
| Producción | Mini PC del minimarket | Uso diario desde el 28/06/2027 |
