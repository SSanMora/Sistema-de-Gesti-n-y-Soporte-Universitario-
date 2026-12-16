from sistema.gestion_solicitudes import GestionSolicitudes

# Estados validos de una solicitud (los mismos que usa GestionSolicitudes)
ESTADO_PENDIENTE = "Pendiente"
ESTADO_EN_ATENCION = "En atención"
ESTADO_RESUELTA = "Resuelta"
ESTADO_CANCELADA = "Cancelada"

ESTADOS_VALIDOS = (
    ESTADO_PENDIENTE,
    ESTADO_EN_ATENCION,
    ESTADO_RESUELTA,
    ESTADO_CANCELADA,
)

# Reglas de transicion permitidas segun el estado actual de la solicitud
TRANSICIONES_VALIDAS = {
    ESTADO_PENDIENTE: (ESTADO_CANCELADA,),
    ESTADO_EN_ATENCION: (ESTADO_RESUELTA, ESTADO_CANCELADA),
    ESTADO_RESUELTA: (),
    ESTADO_CANCELADA: (),
}


# Esta clase controla el proceso de atencion y los cambios de estado de las solicitudes
class AtencionSolicitudes:

    # Recibe el gestor existente para trabajar sobre su cola FIFO y su lista enlazada
    def __init__(self, gestion):

        # Verificamos que nos pasen una instancia valida de GestionSolicitudes
        if not isinstance(gestion, GestionSolicitudes):
            raise TypeError("'gestion' debe ser una instancia de GestionSolicitudes.")

        # Guardamos la referencia al gestor (no se duplica ningun registro)
        self.gestion = gestion

    # Consulta cual es la siguiente solicitud pendiente sin retirarla de la cola
    def consultar_siguiente(self):

        # Devolvemos la solicitud que esta al frente de la cola (o None si esta vacia)
        return self.gestion.cola_pendientes.consultar_frente()

    # Atiende la siguiente solicitud pendiente siguiendo el orden FIFO
    def atender_siguiente(self):

        # Recorremos el frente de la cola hasta encontrar una solicitud pendiente o vaciarla
        while True:

            # Retiramos la primera solicitud de la cola
            solicitud = self.gestion.cola_pendientes.desencolar()

            # Si la cola esta vacia, no hay solicitudes por atender
            if solicitud is None:
                return None

            # Verificamos que la solicitud siga en estado pendiente antes de atenderla
            if solicitud.estado == ESTADO_PENDIENTE:

                # Cambiamos su estado de pendiente a en atencion
                solicitud.estado = ESTADO_EN_ATENCION

                # Devolvemos la solicitud que entro en atencion
                return solicitud

    # Cambia el estado de una solicitud respetando las reglas de transicion
    def cambiar_estado(self, id_solicitud, nuevo_estado):

        # Validamos que el identificador sea texto
        if not isinstance(id_solicitud, str):
            raise TypeError("El identificador debe ser texto.")

        # Quitamos espacios sobrantes del identificador
        id_limpio = id_solicitud.strip()

        # Validamos que el identificador no este vacio
        if not id_limpio:
            raise ValueError("El identificador es obligatorio y no puede estar vacío.")

        # Validamos que el nuevo estado sea texto
        if not isinstance(nuevo_estado, str):
            raise TypeError("El estado debe ser texto.")

        # Quitamos espacios sobrantes del nuevo estado
        nuevo_estado = nuevo_estado.strip()

        # Validamos que el nuevo estado sea uno de los estados permitidos
        if nuevo_estado not in ESTADOS_VALIDOS:
            raise ValueError(
                "Estado no valido. Use: " + ", ".join(ESTADOS_VALIDOS) + "."
            )

        # Buscamos la solicitud en la lista enlazada del historial
        solicitud = self.gestion.solicitudes.buscar(id_limpio)

        # Si no existe ninguna solicitud con ese identificador, devolvemos False
        if solicitud is None:
            return False

        # Verificamos si el cambio de estado esta permitido segun el estado actual
        if (
            solicitud.estado not in TRANSICIONES_VALIDAS
            or nuevo_estado not in TRANSICIONES_VALIDAS[solicitud.estado]
        ):
            return False

        # Si la solicitud estaba pendiente, la retiramos de la cola FIFO
        # Esto conserva el orden de las demas pendientes y mantiene el historial en la lista enlazada
        if solicitud.estado == ESTADO_PENDIENTE:
            if not self.gestion.cola_pendientes.eliminar_por_id(id_limpio):
                return False

        # Actualizamos el estado directamente en la solicitud del historial
        solicitud.estado = nuevo_estado

        # Indicamos que el cambio de estado se realizo correctamente
        return True

    # Marca una solicitud en atencion como resuelta
    def resolver_solicitud(self, id_solicitud):

        # Delegamos en cambiar_estado para validar el ID y las reglas de transicion
        return self.cambiar_estado(id_solicitud, ESTADO_RESUELTA)

    # Cancela una solicitud que todavia no haya sido resuelta ni cancelada
    def cancelar_solicitud(self, id_solicitud):

        # Delegamos en cambiar_estado para validar el ID, las reglas y el retiro de la cola
        return self.cambiar_estado(id_solicitud, ESTADO_CANCELADA)
