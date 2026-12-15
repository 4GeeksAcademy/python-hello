# 📋 Guía de Uso - Gestor de Tareas

## 🚀 Iniciar el Programa

```bash
uv run main.py
```

El programa iniciará con un menú interactivo y automáticamente cargará cualquier tarea guardada anteriormente.

---

## 📖 Opciones del Menú

### 1️⃣ Agregar Nueva Tarea
```
Selecciona una opción (1-6): 1
Ingresa el título de la tarea: Comprar leche
✓ Tarea agregada: Comprar leche
```
- Permite agregar cuantas tareas desees en la misma sesión
- El título se valida automáticamente
- Cada tarea recibe un ID único

### 2️⃣ Ver Todas las Tareas
```
Selecciona una opción (1-6): 2

========== LISTA DE TAREAS ==========
[1] [ ] Comprar leche
[2] [ ] Terminar proyecto
[3] [ ] Llamar doctor
=====================================
```
- Muestra todas las tareas con posiciones numéricas
- `[ ]` = no completada
- `[✓]` = completada
- Las posiciones se pueden usar para eliminar tareas

### 3️⃣ Eliminar una Tarea
```
Selecciona una opción (1-6): 3

========== LISTA DE TAREAS ==========
[1] [ ] Comprar leche
[2] [ ] Terminar proyecto
[3] [ ] Llamar doctor
=====================================

Ingresa el número de la tarea a eliminar: 2
✓ Tarea eliminada: Terminar proyecto
```
- Primero muestra la lista actual
- Luego pide el número de posición
- La lista se reindexiza automáticamente

### 4️⃣ Guardar Tareas
```
Selecciona una opción (1-6): 4
✓ Tareas guardadas en todos.csv (2 tarea(s))
```
- Guarda las tareas en `todos.csv`
- Archivo en formato CSV estándar
- Se crea en la misma carpeta que `main.py`

### 5️⃣ Cargar Tareas
```
Selecciona una opción (1-6): 5
✓ Tareas cargadas desde todos.csv (2 tarea(s))
```
- Carga tareas desde `todos.csv`
- Reemplaza la lista actual en memoria
- Se ejecuta automáticamente al iniciar

### 6️⃣ Salir
```
Selecciona una opción (1-6): 6

¿Deseas guardar antes de salir? (s/n): s
✓ Tareas guardadas en todos.csv (2 tarea(s))
✓ ¡Hasta luego!
```
- Pregunta si deseas guardar antes de salir
- Recomendado responder `s` para no perder cambios

---

## 📊 Formato de Almacenamiento (todos.csv)

El archivo `todos.csv` tiene esta estructura:

```csv
id,title,completed
1,Comprar leche,False
2,Terminar proyecto,False
3,Llamar doctor,False
```

**Características:**
- Formato CSV estándar (separado por comas)
- Encabezados: `id`, `title`, `completed`
- Fácil de leer y editar manualmente si es necesario
- Completamente compatible con Excel, Google Sheets, etc.

---

## 💡 Ejemplo de Sesión Completa

```
╔════════════════════════════════╗
║  GESTOR DE TAREAS - BIENVENIDA ║
╚════════════════════════════════╝

ℹ Archivo todos.csv no encontrado. Comenzando con lista vacía.

========== MENÚ PRINCIPAL ==========
1. Agregar nueva tarea
2. Ver todas las tareas
3. Eliminar una tarea
4. Guardar tareas
5. Cargar tareas
6. Salir
====================================
Selecciona una opción (1-6): 1
Ingresa el título de la tarea: Estudiar Python
✓ Tarea agregada: Estudiar Python

========== MENÚ PRINCIPAL ==========
1. Agregar nueva tarea
2. Ver todas las tareas
3. Eliminar una tarea
4. Guardar tareas
5. Cargar tareas
6. Salir
====================================
Selecciona una opción (1-6): 1
Ingresa el título de la tarea: Hacer ejercicio
✓ Tarea agregada: Hacer ejercicio

========== MENÚ PRINCIPAL ==========
1. Agregar nueva tarea
2. Ver todas las tareas
3. Eliminar una tarea
4. Guardar tareas
5. Cargar tareas
6. Salir
====================================
Selecciona una opción (1-6): 2

========== LISTA DE TAREAS ==========
[1] [ ] Estudiar Python
[2] [ ] Hacer ejercicio
=====================================

========== MENÚ PRINCIPAL ==========
1. Agregar nueva tarea
2. Ver todas las tareas
3. Eliminar una tarea
4. Guardar tareas
5. Cargar tareas
6. Salir
====================================
Selecciona una opción (1-6): 4
✓ Tareas guardadas en todos.csv (2 tarea(s))

========== MENÚ PRINCIPAL ==========
1. Agregar nueva tarea
2. Ver todas las tareas
3. Eliminar una tarea
4. Guardar tareas
5. Cargar tareas
6. Salir
====================================
Selecciona una opción (1-6): 6

¿Deseas guardar antes de salir? (s/n): n
✓ ¡Hasta luego!
```

---

## ⚙️ Funciones Disponibles

Si deseas usar las funciones directamente en Python:

```python
from main import add_one_task, print_list, delete_task, save_todos, load_todos

# Agregar tarea
add_one_task("Mi tarea")

# Ver tareas
print_list()

# Eliminar tarea en posición 1
delete_task(1)

# Guardar
save_todos()

# Cargar
load_todos()
```

---

## 🔍 Validaciones y Manejo de Errores

El programa valida:

✅ **Títulos no vacíos**
```
Ingresa el título de la tarea: 
✗ El título no puede estar vacío.
```

✅ **Posiciones válidas**
```
Ingresa el número de la tarea a eliminar: 10
✗ Error: No existe tarea en posición 10
```

✅ **Entrada numérica correcta**
```
Ingresa el número de la tarea a eliminar: abc
✗ Error: Debe proporcionar un número válido
```

---

## 📁 Archivos

- **main.py** - Programa principal
- **todos.csv** - Archivo de almacenamiento (se crea automáticamente)
- **COMPROBACIONES.md** - Detalles exhaustivos de las pruebas
- **GUIA_USO.md** - Esta guía

---

## ✅ Características

✅ Almacenamiento en memoria durante la sesión
✅ Persistencia en archivo CSV
✅ Interfaz CLI interactiva y amigable
✅ Validación de entrada
✅ Reindexización automática al eliminar
✅ Carga automática al iniciar
✅ Solo librerías estándar de Python

---

## 🛠️ Requisitos

- Python 3.15 o superior
- Ningún paquete externo (solo librerías estándar)

---

**¡Listo para usar!** 🚀
