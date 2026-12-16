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

# Esta clase se encarga de consultar la informacion almacenada y generar resumenes
class ConsultasReportes:

    # Recibe el gestor existente para trabajar sobre su lista enlazada
    def __init__(self, gestion):

        # Verificamos que nos pasen el gestor correcto
        if not isinstance(gestion, GestionSolicitudes):
            raise TypeError("'gestion' debe ser una instancia de GestionSolicitudes.")

        # Guardamos la referencia al gestor (no se copia ningun registro)
        self.gestion = gestion

    # Consulta las solicitudes que tienen un estado determinado
    def consultar_por_estado(self, estado):

        # Validamos que el estado sea texto
        if not isinstance(estado, str):
            raise TypeError("El estado debe ser texto.")

        # Quitamos espacios sobrantes
        estado = estado.strip()

        # Validamos que sea uno de los estados permitidos
        if estado not in ESTADOS_VALIDOS:
            raise ValueError(
                "Estado no valido. Use: " + ", ".join(ESTADOS_VALIDOS) + "."
            )

        # Lista que guarda referencias a las solicitudes encontradas
        resultados = []

        # Comenzamos el recorrido desde el primer nodo de la lista enlazada
        actual = self.gestion.solicitudes.cabeza

        # Recorremos todos los nodos
        while actual is not None:

            # Si el estado coincide, guardamos la referencia
            if actual.solicitud.estado == estado:
                resultados.append(actual.solicitud)

            # Avanzamos al sgte nodo
            actual = actual.siguiente

        # Devolvemos las solicitudes encontradas
        return resultados

    # Devuelve todas las solicitudes registradas
    def listar_solicitudes(self):

        # Lista que guarda referencias a todas las solicitudes
        resultados = []

        # Comenzamos el recorrido desde el primer nodo
        actual = self.gestion.solicitudes.cabeza

        # Recorremos todos los nodos
        while actual is not None:
            resultados.append(actual.solicitud)
            actual = actual.siguiente

        # Devolvemos todas las solicitudes
        return resultados

    # Muestra por pantalla los datos de una solicitud
    def mostrar_solicitud(self, solicitud):

        print("ID:          ", solicitud.id_solicitud)
        print("Fecha y hora:", solicitud.fecha_hora)
        print("Solicitante: ", solicitud.solicitante)
        print("Rol:         ", solicitud.rol_solicitante)
        print("Tipo:        ", solicitud.tipo)
        print("Descripción: ", solicitud.descripcion)
        print("Estado:      ", solicitud.estado)

    # Muestra por pantalla los datos de cada solicitud de una coleccion
    # Si no se le pasa nada, muestra todas las solicitudes registradas
    def mostrar_solicitudes(self, solicitudes=None):

        # Si no se indica una coleccion, usamos todas las solicitudes
        if solicitudes is None:
            solicitudes = self.listar_solicitudes()

        # Si no hay nada que mostrar, lo informamos
        if len(solicitudes) == 0:
            print("No hay solicitudes para mostrar.")
            return

        # Mostramos los datos de cada solicitud separados por una linea
        for solicitud in solicitudes:
            self.mostrar_solicitud(solicitud)
            print("-" * 40)

    # Genera el total de solicitudes y el conteo por estado
    def generar_estadisticas(self):

        # Inicializamos los contadores en cero
        estadisticas = {
            ESTADO_PENDIENTE: 0,
            ESTADO_EN_ATENCION: 0,
            ESTADO_RESUELTA: 0,
            ESTADO_CANCELADA: 0,
            "Total": 0,
        }

        # Comenzamos el recorrido desde el primer nodo
        actual = self.gestion.solicitudes.cabeza

        # Con un solo recorrido contamos el total y cada estado
        while actual is not None:

            estado = actual.solicitud.estado

            # Aumentamos el contador del estado correspondiente
            if estado in estadisticas:
                estadisticas[estado] += 1

            # Aumentamos el total
            estadisticas["Total"] += 1

            # Avanzamos al sgte nodo
            actual = actual.siguiente

        # Devolvemos el resumen
        return estadisticas

    # Muestra por pantalla el resumen de estadisticas
    def mostrar_estadisticas(self):

        estadisticas = self.generar_estadisticas()

        print("ESTADISTICAS DEL SISTEMA")
        print("Total de solicitudes:", estadisticas["Total"])
        print("Pendientes:          ", estadisticas[ESTADO_PENDIENTE])
        print("En atención:         ", estadisticas[ESTADO_EN_ATENCION])
        print("Resueltas:           ", estadisticas[ESTADO_RESUELTA])
        print("Canceladas:          ", estadisticas[ESTADO_CANCELADA])
