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

    # Atiende la sgte solicitud pendiente siguiendo el orden FIFO
    def atender_siguiente(self):

        # Retiramos la primera solicitud de la cola
        solicitud = self.cola_pendientes.desencolar()

        # Verificamos si existen solicitudes pendientes
        if solicitud is None:
            return None

        # Cambiamos el estado de la solicitud 
        solicitud.estado = "En atención"

        # Devolvemos la solicitud que esta siendo atendida
        return solicitud

    # Cambia el estado de una solicitud segun las transiciones permitidas
    def cambiar_estado(self, id_solicitud, nuevo_estado):

        # Buscamos la solcitud por su identificador
        solicitud = self.consultar_solicitud(id_solicitud)

        # Verificamos si la solicitud existe
        if solicitud is None:
            return False

        # Definimos los cambios de estado permitidos
        transiciones = {
            "Pendiente": ["En atención", "Cancelada"],
            "En atención": ["Resuelta", "Cancelada"],
            "Resuelta": [],
            "Cancelada": []
        }

        # Verificamos si el nuevo estado esta permitido o es valido 
        if nuevo_estado not in transiciones[solicitud.estado]:
            return False

        # Si se cancela una solicitud pendiente, la retiramos de la cola 
        if solicitud.estado == "Pendiente" and nuevo_estado == "Cancelada":
            self.cola_pendientes.eliminar_por_id(id_solicitud)

        # Actualizamos el estado de la solicitud
        solicitud.estado = nuevo_estado

        # Indicamos que el cambio de estado fue exitoso
        return True

    # Consulta todas las solicitudes que tienen un estado determinado
    def consultar_por_estado(self, estado):

        # Creamos una lista para almacenar los resultados
        resultados = []

        # Comenzamos el recorrdio desde el primer nodo
        actual = self.solicitudes.cabeza

        # Recorremos toda la lista enlazada
        while actual is not None:

            # Verificamos si el estado coincide con el buscado
            if actual.solicitud.estado == estado:
                resultados.append(actual.solicitud)

            # Avanzamos al sgte nodo
            actual = actual.siguiente

        # Devolvemos la lista de solicitudes encontradas
        return resultados

    # Obtiene todas las solicitudes registradas en el sistema
    def listar_solicitudes(self):

        # Creamos una lista para almacenar las solicitudes
        resultados = []

        # Comenzamos desde el primer nodo de la lista enlazada
        actual = self.solicitudes.cabeza

        # Recorremos todos los nodos de la lista
        while actual is not None:

            # Agregamos la solicitud actual a los resultados
            resultados.append(actual.solicitud)

            # Avanzamos al sgte nodo
            actual = actual.siguiente

        # Devolvemos todas las solicitudes registradas en el sistema
        return resultados

    # Genera un resumen de las solicitudes registradas
    def generar_estadisticas(self):

        # Inicializamos los contadores de cada estado
        estadisticas = {
            "Pendiente": 0,
            "En atención": 0,
            "Resuelta": 0,
            "Cancelada": 0
        }

        # Contador del total de solicitudes
        total = 0

        # Comenzamos el recorrido desde el primer nodo
        actual = self.solicitudes.cabeza

        # Recorremos todas las solicitudes registradas
        while actual is not None:

            # Obtenemos el estado de la solicitud actual
            estado = actual.solicitud.estado

            # Aumentamos el contador correspondiente
            if estado in estadisticas:
                estadisticas[estado] += 1

            # Aumentamos el total de solicitudes
            total += 1

            # Avanzamos al sgte nodo
            actual = actual.siguiente

        # Agregamos el total al resumen
        estadisticas["Total"] = total

        # Devolvemos las estaisticas
        return estadisticas
    
    

