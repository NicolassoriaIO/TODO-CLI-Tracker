# Task Tracker CLI

Una aplicación de línea de comandos (CLI) para gestionar tareas personales. Permite agregar, listar, actualizar, eliminar y cambiar el estado de tus tareas, almacenando todo en un archivo JSON local.

## Características

- **Agregar tareas** con descripción, estado inicial `todo` y fechas de creación/actualización automáticas.
- **Listar tareas**: todas o filtradas por estado (`todo`, `in-progress`, `done`).
- **Actualizar descripción** de una tarea existente por su ID.
- **Eliminar tareas** por su ID.
- **Cambiar estado** de una tarea a `done` o `in-progress`.
- **Persistencia de datos** en archivo JSON (`task.json`).
- **Manejo de errores** para entradas inválidas, IDs inexistentes o argumentos faltantes.

## Requisitos

- Python 3.x (no requiere librerías externas; solo usa módulos de la biblioteca estándar: `sys`, `json`, `datetime`).

## Instalación

1. Clona o descarga este repositorio.
2. Navega hasta la carpeta del proyecto.
3. El archivo `task.json` se creará automáticamente la primera vez que ejecutes un comando.

## Uso

Ejecuta el script desde la terminal con el siguiente formato:

```
python task-cli.py <comando> [argumentos]
```

### Comandos disponibles

| Comando | Descripción | Ejemplo |
|---------|-------------|---------|
| `add` | Agrega una nueva tarea. | `python task-cli.py add "Buy groceries"` |
| `list` | Muestra todas las tareas. | `python task-cli.py list` |
| `list <estado>` | Muestra tareas filtradas por estado. | `python task-cli.py list done` |
| `update` | Actualiza la descripción de una tarea. | `python task-cli.py update 1 "Buy groceries and cook"` |
| `delete` | Elimina una tarea por su ID. | `python task-cli.py delete 1` |
| `mark-done` | Marca una tarea como completada. | `python task-cli.py mark-done 1` |
| `mark-in-progress` | Marca una tarea como en progreso. | `python task-cli.py mark-in-progress 1` |

### Estados válidos

- `todo` — Tarea pendiente (estado por defecto al crear).
- `in-progress` — Tarea en progreso.
- `done` — Tarea completada.

## Ejemplos de uso

```
# Agregar tareas
python task-cli.py add "Buy groceries"
python task-cli.py add "Write project report"
python task-cli.py add "Go to the gym"

# Listar todas las tareas
python task-cli.py list

# Listar solo las pendientes
python task-cli.py list todo

# Marcar una tarea como en progreso
python task-cli.py mark-in-progress 2

# Marcar una tarea como completada
python task-cli.py mark-done 1

# Actualizar la descripción de una tarea
python task-cli.py update 3 "Go to the gym and run 5km"

# Eliminar una tarea
python task-cli.py delete 2

# Listar solo las completadas
python task-cli.py list done
```

## Estructura del archivo JSON

Las tareas se almacenan en `task.json` con el siguiente formato:

```json
[
    {
        "id": 1,
        "description": "Buy groceries",
        "status": "todo",
        "createdAt": "2026-08-15T21:30:00",
        "updatedAt": "2026-08-15T21:30:00"
    }
]
```

- `id`: Identificador único (entero, autoincremental, nunca reutilizado).
- `description`: Descripción de la tarea.
- `status`: Estado actual (`todo`, `in-progress`, `done`).
- `createdAt`: Fecha y hora de creación (formato ISO 8601).
- `updatedAt`: Fecha y hora de la última modificación.

## Manejo de errores

La aplicación valida los siguientes casos:

- Comando faltante o no reconocido.
- Faltan argumentos obligatorios (por ejemplo, `add` sin descripción o `delete` sin ID).
- ID no numérico (se valida con conversión a entero).
- Tarea con ID inexistente.
- Filtro de `list` sin resultados.

## Notas

- No se requieren librerías de terceros; todo está implementado con módulos nativos de Python.
- El archivo `task.json` se crea automáticamente si no existe.
- Los IDs son permanentes: si eliminas la tarea con ID 2, la siguiente tarea nueva recibirá ID 3 (no se reutiliza el 2).
```
https://roadmap.sh/projects/task-tracker
