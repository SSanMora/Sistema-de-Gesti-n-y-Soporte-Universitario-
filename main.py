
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


