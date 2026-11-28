<div align="center">
  <img src="assets/icon-180.png" width="72" height="72" alt="">
  <h1>taskApp</h1>
  <p><strong>La bitácora de trabajo de tus tiendas.</strong></p>
  <p>Una PWA autohospedada para registrar tareas por sucursal, trabajar sin conexión y consultar informes de la jornada.</p>
  <p>
    <img src="https://img.shields.io/badge/Rust-30363d?style=flat-square&logo=rust&logoColor=white" alt="Rust">
    <img src="https://img.shields.io/badge/Axum-30363d?style=flat-square" alt="Axum">
    <img src="https://img.shields.io/badge/SQLite-30363d?style=flat-square&logo=sqlite&logoColor=white" alt="SQLite">
    <img src="https://img.shields.io/badge/Docker-30363d?style=flat-square&logo=docker&logoColor=white" alt="Docker">
    <img src="https://img.shields.io/badge/PWA-30363d?style=flat-square" alt="PWA">
  </p>
  <p><a href="#funciones">Funciones</a> · <a href="#galería">Galería</a> · <a href="#instalación-rápida">Instalación</a> · <a href="docs/usuarios.md">Usuarios</a> · <a href="docs/despliegue.md">Despliegue</a></p>
</div>

<p align="center">
  <a href="docs/media/cover.png"><img src="docs/media/cover.png" alt="Panel Hoy de taskApp en escritorio y móvil, con sucursales y tareas ficticias" width="960" height="504"></a>
</p>

taskApp es una herramienta de uso interno para equipos de tiendas. Se instala en un servidor propio, se usa desde el teléfono o la computadora y guarda los cambios pendientes en el dispositivo cuando no hay conexión.

## Funciones

| Registro en sucursal | Consulta de la jornada |
| --- | --- |
| Crea tareas individuales o varios trabajos para una sucursal en un mismo envío. | Filtra por tienda y revisa el historial paginado. |
| Completa cada tarea con su trabajo, intervención, estado y observaciones. | Explora cinco gráficos interactivos por fecha, tienda, estado, trabajo e intervención. |
| Guarda cambios sin conexión y sincronízalos al volver a estar en línea. | Exporta la jornada a Excel o genera un informe PDF. |
| Administra cuentas y permisos desde una instalación autohospedada. | Consulta una copia local limitada en el dispositivo. |

## Galería

Las imágenes usan exclusivamente información ficticia. Abre una captura para ver su tamaño original.

<details>
<summary>Ver las 9 capturas del producto</summary>

### Hoy · escritorio

<a href="docs/media/desktop.png"><img src="docs/media/desktop.png" alt="Vista Hoy en escritorio con tareas de sucursales ficticias" width="900"></a>

### Hoy · móvil

<a href="docs/media/mobile.png"><img src="docs/media/mobile.png" alt="Vista Hoy en móvil con tareas de sucursales ficticias" width="390"></a>

### Carga múltiple · escritorio

<a href="docs/media/task-batch.png"><img src="docs/media/task-batch.png" alt="Formulario de dos tareas para una sucursal en escritorio" width="820"></a>

### Carga múltiple · móvil

<a href="docs/media/task-batch-mobile.png"><img src="docs/media/task-batch-mobile.png" alt="Formulario móvil completo con dos tareas, campos compartidos y botón de guardado" width="390"></a>

### Gráficos · escritorio

<a href="docs/media/charts-desktop.png"><img src="docs/media/charts-desktop.png" alt="Vista completa de analítica con los cinco gráficos y datos ficticios" width="900"></a>

### Trabajo sin conexión · móvil

<a href="docs/media/offline-mobile.png"><img src="docs/media/offline-mobile.png" alt="Vista móvil del dispositivo con dos tareas ficticias pendientes de sincronización" width="390"></a>

### Administración de usuarios

<a href="docs/media/users-desktop.png"><img src="docs/media/users-desktop.png" alt="Administración de cuentas con una cuenta de prueba ficticia" width="900"></a>

### Informe PDF

<a href="docs/media/report.png"><img src="docs/media/report.png" alt="Primera página del informe PDF de tareas con datos ficticios" width="480"></a>

### Exportación Excel

<a href="docs/media/excel.png"><img src="docs/media/excel.png" alt="Hoja Actividades en Excel con datos ficticios" width="900"></a>

</details>

## Instalación rápida

Necesitas Git, Docker y Docker Compose.

```bash
git clone https://github.com/mateoschreiber/taskApp.git
cd taskApp
docker compose up --build -d
```

Abre [taskApp local](http://127.0.0.1:8080). En una base de prueba nueva, inicia sesión como `admin` con contraseña `admin`. El servicio local solo escucha en esta computadora. Si el puerto 8080 está ocupado, define `TASKAPP_PORT` en `.env`. SQLite guarda los datos en el volumen `tasks`, que persiste al recrear el contenedor.

Para un servidor compartido, configura [HTTPS y el despliegue de producción](docs/despliegue.md#producción); cambia la contraseña inicial antes de usar datos de trabajo.

## Registrar tareas

En **Nueva tarea**, elige una sucursal y completa los datos compartidos. Agrega bloques para registrar varios trabajos y guarda entre 1 y 100 tareas en un solo envío. El servidor valida todo el lote y lo guarda de manera atómica. Si se repite un envío después de una interrupción, no duplica las tareas.

**Hoy** presenta los registros de la jornada y permite filtrar por tienda. **Historial** lista las tareas de la más reciente a la más antigua, con paginación y filtro de cuenta para administración.

## Analítica e informes

**Gráficos** ofrece rangos diarios, semanales, mensuales o anuales y permite abrir las tareas detrás de una barra. Desde **Historial → Exportar** puedes descargar una hoja editable de Excel o un informe PDF A4. El administrador puede incluir todas las cuentas o elegir una.

## Trabajo sin conexión

Abre la aplicación e inicia sesión con conexión antes de ir a una tienda. La PWA conserva el catálogo y una copia limitada de las tareas propias de los últimos 30 días. Desde **Dispositivo** puedes registrar tareas y lotes; la cola se sincroniza cuando vuelve la conexión. El historial completo, las exportaciones y los datos de otras cuentas requieren conexión.

Consulta [Usuarios y permisos](docs/usuarios.md) para cuentas, recuperación y uso en navegadores compartidos.

## Arquitectura

Rust y Axum sirven HTML renderizado con Askama. JavaScript nativo, un *Service Worker* e IndexedDB proporcionan la PWA y la cola local. SQLite guarda tareas, cuentas y sesiones. El servidor genera Excel con `rust_xlsxwriter` y PDF con Typst.

[Arquitectura y diagrama](docs/arquitectura.md) · [Despliegue y respaldos](docs/despliegue.md) · [Desarrollo y pruebas](docs/desarrollo.md) · [Cambios](CHANGELOG.md) · [Seguridad](SECURITY.md)

taskApp es un repositorio público sin una licencia general identificada; su uso descrito es interno. La publicación del código no concede por sí sola una licencia de uso, modificación o distribución.
