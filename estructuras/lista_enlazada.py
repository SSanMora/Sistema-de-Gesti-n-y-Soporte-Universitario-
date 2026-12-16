# Nodo que formará parte de la lista enlazada.
# Cada nodo contiene un objeto de tipo Solicitud y una referencia al siguiente nodo en la lista.
class Nodo:

    # Inicializamos el nodo con una solicitud
    def __init__(self, solicitud):

        # Este es el dato que almacena el nodo
        self.solicitud = solicitud

        # Este referencia al sgte nodo, inicialmente no esta conectado a ningun otro nodo
        self.siguiente = None  

# Esta estructura nos permite almacenar solicitudes mediante nodos enlazados
class ListaEnlazada:

    # Inicializamos la lista enlazada vacía
    def __init__(self):

        # Referencia al primer nodo de la lista
        # si la lista est vacia, no existe un primer nodo
        self.cabeza = None 

    # Aqui se agrega una nueva solicitud al final de la lista enlazada
    def agregar(self, solicitud):

        # Creamos un nuevo nodo que contiene la solicitud recibida
        nuevo_nodo = Nodo(solicitud)

        # Si la lista está vacía, el nuevo nodo sera el primero
        if self.cabeza is None:
            self.cabeza = nuevo_nodo

        else:
            # Comenzamos el recorrido desde el primer nodo
            actual = self.cabeza

            # Avanzamos hasta encontrar el ultimo nodo
            while actual.siguiente is not None:
                actual = actual.siguiente

            # Conectamos el ultimo nodo con el nuevo nodo
            actual.siguiente = nuevo_nodo

    def buscar(self, id_solicitud):

        # Comenzamos el recorrido desde el primer nodo
        actual = self.cabeza

        # Recorremos la lista mientras existan nodos por revisar
        while actual is not None:

            # Comparamos el ID de la solicitud actual con el ID buscado
            if actual.solicitud.id_solicitud == id_solicitud:

                # Si coinciden, devuelve la solicitud
                return actual.solicitud  

            # Si no, avanzamos al sgte
            actual = actual.siguiente

        
        # Si terminamos el recorrido, la solicitud no existe
        return None  

    # Muestra los indentificadores de todas las solicitudes almacenadas
    def mostrar(self):

        # Comenzamos el recorrido desde el primer nodo
        actual = self.cabeza 

        # Verificamos si la lista se encuentra vacia 
        if actual is None:
            print("No hay solicitudes registradas")
            return

        # Recorremos la lista mientras existen nodos
        while actual is not None:

            # Mostramos el identificador de la solicitud actual
            print("Solicitud:", actual.solicitud.id_solicitud)

            # Avanzamos al sgte nodo
            actual = actual.siguiente