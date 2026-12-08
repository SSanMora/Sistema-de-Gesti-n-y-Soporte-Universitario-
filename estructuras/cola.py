# Nodo que forma parte de la cola de solicitudes
# Cada nodo almacena una solicitud y una referencia al sgte nodo
class NodoCola:

    # Inicializa el nodo con una solicitud
    def __init__(self, solicitud):

        # Dato que almacena el nodo
        self.solicitud = solicitud

        # Referencia al sgte nodo de la cola
        # Inicialmente el nodo no esta conectado a otro
        self.siguiente = None

# Estructura de datos que organiza las solicitudes pendientes
# Siguiendo el principio FIFO ( primero en entrar, primero en salir)
class Cola: 

    # Inicializa la cola vacia
    def __init__(self):

        # Referencia a la primera solicitud que sera atendida
        self.frente = None

        # Referencia a la ultima solicitud que ingreso a la cola
        self.final = None

    # Agrega una solicitud al final de la cola
    def encolar(self, solicitud):

        # Creamos un nuevo nodo para la solicitud recibida
        nuevo_nodo = NodoCola(solicitud)

        # Si la cola esta vacia, el nuevo nodo será el frente y el final
        if self.frente is None:
            self.frente = nuevo_nodo
            self.final = nuevo_nodo

        else:
            # Conectamos el ultimo nodo actual con el nuevo nodo
            self.final.siguiente = nuevo_nodo

            # Actualizamos la referencia al ultimo nodo
            self.final = nuevo_nodo

    # Retira y devuelve la solicitud que esta al frende de la cola
    def desencolar(self):

        # Si la cola esta vacia, no hay solicitudes que retirar
        if self.frente is None:
            return None

        # Guardamos la solicitud que vamos a retirar
        solicitud = self.frente.solicitud

        # Avanzamos el frente al sgte nodo de la cola
        self.frente = self.frente.siguiente

        # Si la cola quedo vacia, tambien actualizamos el final
        if self.frente is None:
            self.final = None

        # Devolvemos la solicitud que fue retirada en primera instancia
        return solicitud
    
    # Consulta la solicitud que esta al frente sin retirarla
    def consultar_frente(self):

        # Si la cola esta vacia, no existe una solicitud por consultar
        if self.frente is None:
            return None

        # Devolvemos la solicitud que esta al frente de la cola
        return self.frente.solicitud

    
