
# Importamos la clase Solicitud desde el modelo.
from modelos.solicitud import Solicitud

# Importamos la estructura de lista enlazada.
from estructuras.lista_enlazada import ListaEnlazada


# Creamos una lista enlazada vacía.
lista_solicitudes = ListaEnlazada()


# Creamos la primera solicitud de ejemplo.
solicitud1 = Solicitud(
    "SOL-001",
    "2026-12-10 08:00",
    "Ana Pérez",
    "Estudiante",
    "Conectividad",
    "No tiene acceso a la red",
    "Pendiente"
)

# Agregamos la primera solicitud a la lista.
lista_solicitudes.agregar(solicitud1)


# Creamos una segunda solicitud de ejemplo.
solicitud2 = Solicitud(
    "SOL-002",
    "2026-12-10 08:15",
    "Carlos Gómez",
    "Docente",
    "Equipos",
    "El computador no enciende",
    "Pendiente"
)

# Agregamos la segunda solicitud a la lista.
lista_solicitudes.agregar(solicitud2)


# Mostramos todas las solicitudes usando el método de la lista enlazada.
lista_solicitudes.mostrar()


# Buscamos una solicitud usando su identificador.
resultado = lista_solicitudes.buscar("SOL-002")

# Mostramos los datos de la solicitud encontrada.
if resultado is not None:
    print("Solicitud encontrada:", resultado.id_solicitud)
    print("Solicitante:", resultado.solicitante)
else:
    print("No se encontró la solicitud.")


# Probamos la búsqueda con un identificador inexistente.
resultado = lista_solicitudes.buscar("SOL-999")

if resultado is None:
    print("No se encontró la solicitud SOL-999.")



# Importamos la estructura de cola.
from estructuras.cola import Cola

# Creamos una cola vacía para las solicitudes pendientes.
cola_solicitudes = Cola()

# Agregamos las solicitudes a la cola en orden de llegada.
cola_solicitudes.encolar(solicitud1)
cola_solicitudes.encolar(solicitud2)

# Comenzamos el recorrido desde el frente de la cola.
actual = cola_solicitudes.frente

# Mostramos las solicitudes en el orden en que serán atendidas.
while actual is not None:
    print("En cola:", actual.solicitud.id_solicitud)

    # Avanzamos al siguiente nodo.
    actual = actual.siguiente



# Retiramos la primera solicitud de la cola.
solicitud_atendida = cola_solicitudes.desencolar()

# Mostramos cuál solicitud fue retirada.
if solicitud_atendida is not None:
    print("Solicitud atendida:", solicitud_atendida.id_solicitud)
else:
    print("La cola está vacía.")

# Mostramos las solicitudes que todavía están en la cola.
actual = cola_solicitudes.frente

while actual is not None:
    print("Pendiente en cola:", actual.solicitud.id_solicitud)
    actual = actual.siguiente


# Consultamos cuál es la siguiente solicitud que será atendida.
siguiente_solicitud = cola_solicitudes.consultar_frente()

# Mostramos la solicitud que está al frente de la cola.
if siguiente_solicitud is not None:
    print("Siguiente solicitud:", siguiente_solicitud.id_solicitud)
else:
    print("La cola está vacía.")

# Retiramos la última solicitud que queda en la cola.
cola_solicitudes.desencolar()

# Consultamos el frente cuando la cola ya está vacía.
siguiente_solicitud = cola_solicitudes.consultar_frente()

# Verificamos que la cola no tenga solicitudes pendientes.
if siguiente_solicitud is None:
    print("La cola está vacía.")