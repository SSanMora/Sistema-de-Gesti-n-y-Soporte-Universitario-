# Importamos las estructuras de datos del proyecto
from estructuras.lista_enlazada import ListaEnlazada
from estructuras.cola import Cola


# Esta clase esta encargada de gestionar las solicitudes de soporte
class GestionSolicitudes:

    # Inicializa las estructuras necesarias para el sistema
    def __init__(self):

        # Almacena todas las solicitudes registradas
        self.solicitudes = ListaEnlazada()

        # Organiza las solicitudes pendientes siguiendo FIFO
        self.cola_pendientes = Cola()

    # Registra una solicitud en el sistema
    def registrar_solicitud(self, solicitud):

        # Verificamos si el identificador ya existe
        if self.solicitudes.buscar(solicitud.id_solicitud) is not None:
            return False

        # Validamos que el estado inicial sea valido
        estados_validos = (
            "Pendiente",
            "En atención",
            "Resuelta",
            "Cancelada"
        )

        if solicitud.estado not in estados_validos:
            return False

        # Agregamos la solicitud a la lista enlazada
        self.solicitudes.agregar(solicitud)

        # Si la solicitud esta pendiente, la agregamos a la cola
        if solicitud.estado == "Pendiente":
            self.cola_pendientes.encolar(solicitud)

        # Aqui indicamos que el registro fue exitoso
        return True

    # Consulta una solicitud utilizando su ID
    def consultar_solicitud(self, id_solicitud):

        # Buscamos la solicitud en la lista enlazada
        solicitud = self.solicitudes.buscar(id_solicitud)

        # Si no existe, devolvemos None
        if solicitud is None:
            return None

        # Si existe, devolvemos la solicitud encontrada
        return solicitud
