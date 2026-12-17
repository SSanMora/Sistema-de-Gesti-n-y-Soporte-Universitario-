
# Sistema de gestión de solicitudes de soporte técnico universitario


Proyecto final de Análisis y Diseño de Algoritmos I de la Universidad del Valle, Sede Tuluá. Aplicación de consola desarrollada en Python para registrar y gestionar solicitudes de soporte de estudiantes, docentes y personal administrativo.

## Funcionalidades

- Registrar solicitudes con identificador único, fecha y hora automáticas.
- Consultar una solicitud por su identificador.
- Listar el historial y filtrar solicitudes por estado.
- Atender solicitudes pendientes en orden de llegada (FIFO).
- Resolver solicitudes en atención y cancelar solicitudes pendientes o en atención.
- Mostrar el total de solicitudes y los conteos por estado.
- Validar campos obligatorios, identificadores duplicados y transiciones de estado.

## Requisitos

- Python 3.
- Una terminal, como PowerShell, o la terminal integrada de Visual Studio Code.

El proyecto utiliza la biblioteca estándar de Python y no requiere instalar paquetes externos. La información se mantiene en memoria durante la ejecución y se pierde al cerrar el programa.

## Instalación y ejecución

1. Descargar o clonar el repositorio.

~~~powershell
git clone git@github.com:SSanMora/Sistema-de-Gesti-n-y-Soporte-Universitario-.git
~~~

Si se usa SSH, GitHub debe tener configurada la clave SSH del usuario. También se puede descargar el repositorio como ZIP desde GitHub y descomprimirlo.

2. Abrir la carpeta del repositorio en Visual Studio Code. Debe ser la carpeta que contiene `main.py`.
3. Abrir la terminal integrada y comprobar la versión de Python.

~~~powershell
python --version
~~~

4. Ejecutar desde la carpeta principal del proyecto.

~~~powershell
python main.py
~~~

En Windows, si `python` no está disponible y se tiene el lanzador `py`, se puede usar `py main.py`.

Si aparece el error «can't open file ... main.py», comprobar la carpeta actual con `Get-Location` y listar sus archivos con `Get-ChildItem`. Entrar en la carpeta que contiene `main.py`. El comando se escribe sin una barra invertida al final.

## Uso del sistema

El menú ofrece las siguientes opciones.

| Opción | Operación |
|---|---|
| 1 | Registrar solicitud |
| 2 | Consultar solicitud por ID |
| 3 | Listar todas las solicitudes |
| 4 | Consultar solicitudes por estado |
| 5 | Atender siguiente solicitud (FIFO) |
| 6 | Resolver solicitud |
| 7 | Cancelar solicitud |
| 8 | Mostrar estadísticas |
| 9 | Salir |

### Ejemplo de uso

1. Seleccionar 1 e ingresar el ID `SOL-001`, el nombre del solicitante, su rol, el tipo y una descripción.
2. Registrar otra solicitud con un ID diferente, por ejemplo `SOL-002`.
3. Seleccionar 5 para pasar SOL-001 a En atención.
4. Seleccionar 6 e ingresar SOL-001 para marcarla como Resuelta.
5. Seleccionar 7 e ingresar SOL-002 para cancelarla mientras esté Pendiente.
6. Seleccionar 8 para consultar los conteos.

Los campos de registro deben contener texto. Los identificadores se comparan tal como se ingresan después de retirar los espacios de los extremos.

### Estados permitidos

| Estado actual | Transición permitida |
|---|---|
| Pendiente | En atención mediante la cola FIFO, o Cancelada |
| En atención | Resuelta o Cancelada |
| Resuelta | Ninguna |
| Cancelada | Ninguna |

## Estructura del proyecto

~~~
.
├── main.py
├── modelos/
│   └── solicitud.py
├── estructuras/
│   ├── lista_enlazada.py
│   └── cola.py
├── sistema/
│   ├── gestion_solicitudes.py
│   ├── registro.py
│   ├── atencion.py
│   └── consultas_reportes.py
└── pruebas/
    └── test_sistema.py
~~~

| Archivo | Responsabilidad |
|---|---|
| `main.py` | Menú interactivo y entrada de datos. |
| `modelos/solicitud.py` | Modelo con ID, fecha y hora, solicitante, rol, tipo, descripción y estado. |
| `estructuras/lista_enlazada.py` | Nodos, inserción, búsqueda secuencial y recorrido. |
| `estructuras/cola.py` | Cola enlazada, encolamiento, desencolamiento y eliminación por ID. |
| `sistema/gestion_solicitudes.py` | Coordina el historial y la cola de pendientes. |
| `sistema/registro.py` | Valida los datos y crea o busca solicitudes. |
| `sistema/atencion.py` | Selecciona la siguiente solicitud y controla los cambios de estado. |
| `sistema/consultas_reportes.py` | Genera listados, filtros y estadísticas. |
| `pruebas/test_sistema.py` | Ejecuta comprobaciones del funcionamiento. |

## Estructuras de datos

La lista enlazada simple conserva todas las solicitudes registradas. La búsqueda por ID y la inserción al final tienen costo O(n), donde n es la cantidad de solicitudes del historial.

La cola FIFO mantiene las solicitudes pendientes mediante referencias al frente y al final. Encolar, desencolar y consultar el frente tienen costo O(1). Eliminar una solicitud por ID puede requerir recorrer la cola y tiene costo O(m), donde m es su tamaño.

Ambas estructuras guardan referencias a los mismos objetos de solicitud. Al atender o cancelar una solicitud pendiente, se retira su nodo de la cola y se conserva el registro en el historial.

## Pruebas

Desde la carpeta principal ejecutar

~~~powershell
python -m pruebas.test_sistema
~~~

Las comprobaciones utilizan `assert` y cubren el modelo, la lista enlazada, la cola FIFO, el registro, los identificadores duplicados, las consultas, las transiciones, la cancelación y las estadísticas. Si una comprobación falla, Python muestra el error y detiene la ejecución. Si todas terminan correctamente, aparece el mensaje «TODAS LAS PRUEBAS FINALIZARON».

En la revisión de esta versión se ejecutaron los 17 bloques de prueba y finalizaron correctamente.

## Solución de problemas

- **No se encuentra main.py.** Abrir la terminal en la carpeta que contiene el archivo y ejecutar `python main.py`.
- **Python no se reconoce.** Comprobar la instalación con `py --version` o configurar Python en el PATH de Windows.
- **No se encuentra un módulo llamado sistema o estructuras.** Ejecutar el programa desde la raíz del repositorio.
- **El ID ya existe.** Elegir un identificador diferente para la nueva solicitud.
- **No se puede resolver una solicitud.** Comprobar que exista y esté en atención.

## Equipo

| Nombre completo | Código estudiantil | Correo electrónico |
|---|---|---|
| Santiago Serrano Morales | 2477006 | serrano.santiago@correounivalle.edu.co |
| Adriana Milena Noscue | 2477336 | adriana.noscue@correounivalle.edu.co |
| Sebastian Cucalon Astorquiza | 2477344 | sebastian.cucalon@correounivalle.edu.co |
| Samuel Esteban Peña Jaramillo | 2477399 | samuel.pena@correounivalle.edu.co |
