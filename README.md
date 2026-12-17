# Sistema de gestión de solicitudes de soporte técnico universitario

Proyecto final de **Análisis y Diseño de Algoritmos I** de la Universidad del Valle, Sede Tuluá. Aplicación desarrollada en Python para registrar y gestionar solicitudes de soporte de estudiantes, docentes y personal administrativo.

El proyecto cuenta con una aplicación de consola y una plataforma web desarrollada con Flask, HTML, CSS y JavaScript, que permite interactuar con el sistema mediante una interfaz gráfica.

## Funcionalidades

- Registrar solicitudes con identificador único, fecha y hora automáticas.
- Consultar una solicitud por su identificador.
- Listar el historial y filtrar solicitudes por estado.
- Atender solicitudes pendientes en orden de llegada (FIFO).
- Resolver solicitudes en atención y cancelar solicitudes pendientes o en atención.
- Mostrar el total de solicitudes y los conteos por estado.
- Validar campos obligatorios, identificadores duplicados y transiciones de estado.
- Registrar opcionalmente el correo institucional del solicitante.
- Consultar las solicitudes desde una interfaz web.
- Buscar solicitudes por identificador, solicitante o correo institucional.
- Filtrar solicitudes por estado y tipo.
- Visualizar indicadores, estadísticas y reportes.
- Consultar notificaciones relacionadas con las operaciones del sistema.

## Requisitos

- Python 3.
- Una terminal, como PowerShell, o la terminal integrada de Visual Studio Code.
- Navegador web para utilizar la plataforma gráfica.
- Flask para ejecutar la aplicación web.

El proyecto utiliza estructuras de datos implementadas manualmente y herramientas auxiliares para la interfaz. La aplicación de consola utiliza la biblioteca estándar de Python. La plataforma web requiere Flask.

La información se mantiene en memoria durante la ejecución y se pierde al cerrar el programa o reiniciar el servidor.

## Instalación y ejecución

### 1. Descargar o clonar el repositorio

```powershell
git clone git@github.com:SSanMora/Sistema-de-Gesti-n-y-Soporte-Universitario-.git
```

Si se usa SSH, GitHub debe tener configurada la clave SSH del usuario. También se puede descargar el repositorio como ZIP desde GitHub y descomprimirlo.

### 2. Abrir el proyecto

Abrir la carpeta del repositorio en Visual Studio Code. Debe ser la carpeta principal que contiene `main.py` y `app.py`.

### 3. Comprobar la versión de Python

Desde la terminal integrada:

```powershell
python --version
```

En Windows, si `python` no está disponible y se tiene el lanzador `py`, se puede utilizar:

```powershell
py --version
```

### 4. Instalar las dependencias

Para ejecutar la aplicación de consola no se requieren paquetes externos.

Para utilizar la plataforma web, instalar Flask:

```powershell
python -m pip install -r requerimientos.txt
```

Si se utiliza el lanzador de Windows:

```powershell
py -m pip install -r requerimientos.txt
```

### 5. Ejecutar la aplicación de consola

Desde la carpeta principal del proyecto:

```powershell
python main.py
```

También se puede utilizar:

```powershell
py main.py
```

La aplicación mostrará el menú interactivo en la terminal.

### 6. Ejecutar la plataforma web SoliEduc

Para iniciar la plataforma web, ejecutar desde la carpeta principal:

```powershell
python app.py
```

O, en Windows:

```powershell
py app.py
```

Si se utiliza una instalación específica de Python, también se puede indicar la ruta completa del ejecutable:

```powershell
& "C:\Program Files\Python314\python.exe" app.py
```

Cuando Flask inicie correctamente, aparecerá una dirección local similar a:

```text
http://127.0.0.1:5000
```

Abrir esa dirección en el navegador para ingresar a SoliEduc.

**Importante:** mantener abierta la terminal mientras se utiliza la plataforma. Para detener el servidor, presionar `Ctrl + C`.

## Uso del sistema de consola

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

## Uso de la plataforma web SoliEduc

SoliEduc es la interfaz gráfica del sistema de gestión de solicitudes. Fue desarrollada utilizando Flask como intermediario entre la interfaz web y la lógica del proyecto implementada en Python.

La plataforma permite realizar las operaciones principales del sistema sin utilizar directamente el menú de consola.

### Módulos de la plataforma

#### 1. Panel principal (Dashboard)

Presenta un resumen general de la información registrada en el sistema.

- Total de solicitudes.
- Solicitudes pendientes.
- Solicitudes en atención.
- Solicitudes resueltas.
- Solicitudes canceladas.
- Gráfico de distribución por estado.
- Listado de solicitudes recientes.
- Accesos rápidos a los módulos principales.

#### 2. Registro de solicitudes

Permite crear nuevos requerimientos de soporte mediante un formulario.

Los campos disponibles son:

- Nombre del solicitante.
- Rol del solicitante: Estudiante, Docente o Administrativo.
- Tipo de solicitud: Hardware, Software, Conectividad, Acceso u Otro.
- Correo institucional (opcional).
- Descripción del requerimiento.

Al registrar una solicitud, el sistema genera automáticamente su identificador y fecha y hora de creación. La solicitud comienza con estado Pendiente.

El correo institucional es opcional. Si no se proporciona, el sistema permite registrar la solicitud normalmente.

#### 3. Gestión de solicitudes

Permite consultar el historial de solicitudes registradas.

Sus funcionalidades incluyen:

- Visualizar el identificador de cada solicitud.
- Consultar el nombre y rol del solicitante.
- Consultar el correo institucional, cuando fue proporcionado.
- Consultar el tipo y descripción del requerimiento.
- Visualizar la fecha y el estado actual.
- Buscar por identificador, solicitante o correo institucional.
- Filtrar por estado y tipo.
- Cancelar solicitudes que todavía se encuentren en Pendiente o En atención.

Las solicitudes canceladas permanecen en el historial para conservar el registro de su existencia.

#### 4. Atención de solicitudes

Este módulo permite gestionar la cola de solicitudes pendientes.

- Consultar la cantidad de solicitudes pendientes.
- Visualizar la siguiente solicitud que debe atenderse.
- Iniciar la atención de la siguiente solicitud.
- Consultar las solicitudes que están En atención.
- Marcar solicitudes como Resueltas.

La atención respeta el principio FIFO (First In, First Out): la primera solicitud que ingresa a la cola es la primera que debe ser atendida.

#### 5. Reportes y estadísticas

Presenta información consolidada sobre el comportamiento del sistema.

Permite consultar:

- Total de solicitudes registradas.
- Cantidad de solicitudes por estado.
- Distribución de solicitudes por tipo.
- Indicadores y porcentajes de gestión.

#### 6. Notificaciones

La plataforma cuenta con un panel de notificaciones para informar sobre eventos relacionados con la gestión de solicitudes.

Permite visualizar las notificaciones recibidas, identificar las que no han sido leídas y marcar todas como leídas.

### Funcionamiento interno de la plataforma web

La plataforma utiliza una arquitectura sencilla de tres partes:

| Componente | Tecnología | Responsabilidad |
|---|---|---|
| Interfaz | HTML, CSS y JavaScript | Presentar los formularios, tablas, indicadores y controles. |
| Servidor | Python y Flask | Recibir las solicitudes de la interfaz y responder mediante servicios API. |
| Lógica del sistema | Python | Ejecutar las operaciones de registro, atención, consultas y reportes utilizando las estructuras de datos del proyecto. |

El flujo general funciona de la siguiente manera:

1. El usuario realiza una operación desde la interfaz web.
2. JavaScript envía los datos al servidor Flask mediante una petición HTTP.
3. Flask recibe la información y utiliza los módulos de gestión del sistema.
4. Las estructuras de datos realizan las operaciones correspondientes.
5. Flask devuelve una respuesta a la interfaz.
6. JavaScript actualiza la información que se muestra en pantalla.

La interfaz web no reemplaza las estructuras de datos implementadas manualmente. La lista enlazada y la cola FIFO continúan siendo utilizadas por la lógica principal del sistema.

**Consideración sobre los datos:** actualmente la información se almacena en memoria. Por lo tanto, los registros y las notificaciones se pierden cuando se detiene o reinicia el servidor Flask. No se utiliza una base de datos.

## Estados permitidos

| Estado actual | Transición permitida |
|---|---|
| Pendiente | En atención mediante la cola FIFO, o Cancelada |
| En atención | Resuelta o Cancelada |
| Resuelta | Ninguna |
| Cancelada | Ninguna |

## Estructura del proyecto

```text
.
├── main.py
├── app.py
├── requerimientos.txt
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
├── pruebas/
│   └── test_sistema.py
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── solicitudes.html
│   ├── registrar.html
│   ├── atencion.html
│   └── reportes.html
└── static/
    ├── css/
    │   └── estilos.css
    └── js/
        ├── aplicacion.js
        ├── solicitudes.js
        ├── registro.js
        └── atencion.js
```

| Archivo | Responsabilidad |
|---|---|
| `main.py` | Menú interactivo y entrada de datos de la aplicación de consola. |
| `app.py` | Servidor Flask, rutas web y servicios API. |
| `requerimientos.txt` | Dependencias necesarias para la plataforma web. |
| `modelos/solicitud.py` | Modelo con ID, fecha y hora, solicitante, rol, tipo, descripción, estado y correo institucional opcional. |
| `estructuras/lista_enlazada.py` | Nodos, inserción, búsqueda secuencial y recorrido. |
| `estructuras/cola.py` | Cola enlazada, encolamiento, desencolamiento y eliminación por ID. |
| `sistema/gestion_solicitudes.py` | Coordina el historial y la cola de pendientes. |
| `sistema/registro.py` | Valida los datos y crea o busca solicitudes. |
| `sistema/atencion.py` | Selecciona la siguiente solicitud y controla los cambios de estado. |
| `sistema/consultas_reportes.py` | Genera listados, filtros y estadísticas. |
| `pruebas/test_sistema.py` | Ejecuta comprobaciones del funcionamiento. |
| `templates/` | Plantillas HTML de los módulos de la plataforma web. |
| `static/css/estilos.css` | Estilos y diseño visual de SoliEduc. |
| `static/js/` | Lógica de interacción de la interfaz web. |

## Estructuras de datos

La lista enlazada simple conserva todas las solicitudes registradas. La búsqueda por ID y la inserción al final tienen costo O(n), donde n es la cantidad de solicitudes del historial.

La cola FIFO mantiene las solicitudes pendientes mediante referencias al frente y al final. Encolar, desencolar y consultar el frente tienen costo O(1). Eliminar una solicitud por ID puede requerir recorrer la cola y tiene costo O(m), donde m es su tamaño.

Ambas estructuras guardan referencias a los mismos objetos de solicitud. Al atender o cancelar una solicitud pendiente, se retira su nodo de la cola y se conserva el registro en el historial.

## Pruebas

El proyecto cuenta con **21 bloques de prueba** que permiten verificar el funcionamiento de las estructuras de datos, las operaciones de registro, la atención de solicitudes, las consultas y la generación de estadísticas.

Las pruebas incluyen casos normales, validaciones, situaciones límite y manejo de errores.

### Casos de prueba implementados

| Prueba | Descripción |
|---|---|
| 1 | Creación del modelo de solicitud. |
| 2 | Funcionamiento de la lista enlazada: inserción y búsqueda. |
| 3 | Funcionamiento de la cola FIFO. |
| 4 | Eliminación de solicitudes de la cola. |
| 4A | Eliminación del primer elemento de la cola. |
| 4B | Eliminación del último elemento de la cola. |
| 4C | Eliminación del único elemento y reutilización de la cola vacía. |
| 5 | Registro de solicitudes. |
| 5A | Validación del correo institucional opcional. |
| 6 | Rechazo de identificadores duplicados. |
| 7 | Validación y búsqueda de solicitudes. |
| 8 | Consulta de solicitudes por estado. |
| 9 | Restricción de transiciones de estado. |
| 10 | Cancelación de solicitudes pendientes. |
| 11 | Atención de solicitudes siguiendo el orden FIFO. |
| 12 | Cambios de estado de las solicitudes. |
| 13 | Listado de solicitudes. |
| 14 | Visualización de una solicitud específica. |
| 15 | Visualización de una colección vacía. |
| 16 | Generación de estadísticas del sistema. |
| 17 | Consultas finales por estado. |

### Ejecutar las pruebas desde la terminal

Abrir PowerShell o la terminal integrada de Visual Studio Code y ubicarse en la carpeta principal del proyecto, donde se encuentran `main.py` y la carpeta `pruebas`.

Ejecutar:

```powershell
python -m pruebas.test_sistema
```

En Windows también se puede utilizar:

```powershell
py -m pruebas.test_sistema
```

Si se utiliza una instalación específica de Python:

```powershell
& "C:\Program Files\Python314\python.exe" -m pruebas.test_sistema
```

Las comprobaciones utilizan `assert` y cubren el modelo, la lista enlazada, la cola FIFO, el registro, los identificadores duplicados, las consultas, las transiciones, la cancelación y las estadísticas.

Si una comprobación falla, Python muestra el error y detiene la ejecución. Si todas terminan correctamente, aparece el mensaje:

```text
TODAS LAS PRUEBAS FINALIZARON
```

En la revisión del proyecto se ejecutaron correctamente los **21 bloques de prueba**, incluyendo las pruebas adicionales de eliminación del primer, último y único elemento de la cola, así como la validación del correo institucional opcional. Todas las comprobaciones finalizaron satisfactoriamente. Se recomienda ejecutar nuevamente las pruebas después de realizar modificaciones para verificar que el sistema continúe funcionando correctamente.

## Solución de problemas

- **No se encuentra main.py.** Abrir la terminal en la carpeta que contiene el archivo y ejecutar `python main.py`.
- **No se encuentra app.py.** Comprobar que la terminal esté ubicada en la carpeta principal del proyecto.
- **Python no se reconoce.** Comprobar la instalación con `py --version` o configurar Python en el PATH de Windows.
- **No se encuentra Flask.** Ejecutar `python -m pip install -r requerimientos.txt`.
- **No se encuentra un módulo llamado sistema o estructuras.** Ejecutar el programa desde la raíz del repositorio.
- **El ID ya existe.** Elegir un identificador diferente para la nueva solicitud.
- **No se puede resolver una solicitud.** Comprobar que exista y esté en atención.
- **No se puede abrir la plataforma web.** Verificar que Flask esté ejecutándose y abrir `http://127.0.0.1:5000`.
- **Los registros desaparecen al reiniciar Flask.** Es el comportamiento esperado porque la información se almacena en memoria y todavía no se utiliza una base de datos.
- **No se encuentra el archivo de entrada.** Comprobar la carpeta actual con `Get-Location` y listar sus archivos con `Get-ChildItem`; ejecutar el comando desde la carpeta principal del proyecto.

## Equipo

| Nombre completo | Código estudiantil | Correo electrónico |
|---|---|---|
| Santiago Serrano Morales | 2477006 | serrano.santiago@correounivalle.edu.co |
| Adriana Milena Noscue | 2477336 | adriana.noscue@correounivalle.edu.co |
| Sebastian Cucalon Astorquiza | 2477344 | sebastian.cucalon@correounivalle.edu.co |
| Samuel Esteban Peña Jaramillo | 2477399 | samuel.pena@correounivalle.edu.co |
