# Importamos las clases y funciones necesarias para las pruebas
from modelos.solicitud import Solicitud
from estructuras.lista_enlazada import ListaEnlazada
from estructuras.cola import Cola
from sistema.gestion_solicitudes import GestionSolicitudes
from sistema.registro import registrar_solicitud, buscar_solicitud
from sistema.atencion import AtencionSolicitudes
from sistema.consultas_reportes import ConsultasReportes


# Creamos una funcion para generar solicitudes de prueba
def crear_solicitud(id_solicitud, solicitante, estado="Pendiente"):
    return Solicitud(
        id_solicitud,
        "2026-12-16 10:00",
        solicitante,
        "Estudiante",
        "Conectividad",
        "Problema de conexion a internet",
        estado
    )


# Inicializamos las clases que vamos a probar
gestion = GestionSolicitudes()
atencion = AtencionSolicitudes(gestion)
reportes = ConsultasReportes(gestion)


print("\n========================================")
print(" PRUEBAS DEL SISTEMA DE SOPORTE TECNICO")
print("========================================")


# ==========================================
# PRUEBA 1: MODELO DE SOLICITUD
# ==========================================

print("\nPRUEBA 1: MODELO DE SOLICITUD")

solicitud = crear_solicitud("SOL-001", "Ana Perez")

assert solicitud.id_solicitud == "SOL-001"
assert solicitud.solicitante == "Ana Perez"
assert solicitud.estado == "Pendiente"

print("La solicitud se creo correctamente.")
print("Resultado: CORRECTO")


# ==========================================
# PRUEBA 2: LISTA ENLAZADA
# ==========================================

print("\nPRUEBA 2: LISTA ENLAZADA")

lista = ListaEnlazada()

primera = crear_solicitud("SOL-101", "Ana Perez")
segunda = crear_solicitud("SOL-102", "Carlos Gomez")

lista.agregar(primera)
lista.agregar(segunda)

assert lista.buscar("SOL-101") is primera
assert lista.buscar("SOL-102") is segunda
assert lista.buscar("SOL-999") is None

print("Las solicitudes se agregaron y buscaron correctamente.")
print("El sistema identifica los ID inexistentes.")
print("Resultado: CORRECTO")


# ==========================================
# PRUEBA 3: COLA FIFO
# ==========================================

print("\nPRUEBA 3: COLA FIFO")

cola = Cola()

primera = crear_solicitud("SOL-201", "Ana Perez")
segunda = crear_solicitud("SOL-202", "Carlos Gomez")
tercera = crear_solicitud("SOL-203", "Laura Martinez")

cola.encolar(primera)
cola.encolar(segunda)
cola.encolar(tercera)

assert cola.consultar_frente() is primera
assert cola.desencolar() is primera
assert cola.desencolar() is segunda
assert cola.desencolar() is tercera
assert cola.desencolar() is None

print("La cola respeta el orden FIFO.")
print("La cola vacia devuelve None.")
print("Resultado: CORRECTO")


# ==========================================
# PRUEBA 4: ELIMINACION DE LA COLA
# ==========================================

print("\nPRUEBA 4: ELIMINACION DE LA COLA")

cola.encolar(crear_solicitud("SOL-301", "Ana Perez"))
cola.encolar(crear_solicitud("SOL-302", "Carlos Gomez"))
cola.encolar(crear_solicitud("SOL-303", "Laura Martinez"))

resultado = cola.eliminar_por_id("SOL-302")

assert resultado is True
assert cola.desencolar().id_solicitud == "SOL-301"
assert cola.desencolar().id_solicitud == "SOL-303"
assert cola.eliminar_por_id("SOL-999") is False

print("La eliminacion conserva el orden de la cola.")
print("El sistema rechaza identificadores inexistentes.")
print("Resultado: CORRECTO")


# ==========================================
# PRUEBA 4A: ELIMINAR EL PRIMER ELEMENTO
# ==========================================

print("\nPRUEBA 4A: ELIMINAR EL PRIMER ELEMENTO")

cola = Cola()

cola.encolar(crear_solicitud("SOL-401", "Ana Perez"))
cola.encolar(crear_solicitud("SOL-402", "Carlos Gomez"))
cola.encolar(crear_solicitud("SOL-403", "Laura Martinez"))

assert cola.eliminar_por_id("SOL-401") is True
assert cola.consultar_frente().id_solicitud == "SOL-402"
assert cola.desencolar().id_solicitud == "SOL-402"
assert cola.desencolar().id_solicitud == "SOL-403"
assert cola.desencolar() is None

print("La cola elimina correctamente el primer elemento.")
print("Los elementos restantes conservan su orden.")
print("Resultado: CORRECTO")


# ==========================================
# PRUEBA 4B: ELIMINAR EL ULTIMO ELEMENTO
# ==========================================

print("\nPRUEBA 4B: ELIMINAR EL ULTIMO ELEMENTO")

cola = Cola()

cola.encolar(crear_solicitud("SOL-501", "Ana Perez"))
cola.encolar(crear_solicitud("SOL-502", "Carlos Gomez"))
cola.encolar(crear_solicitud("SOL-503", "Laura Martinez"))

assert cola.eliminar_por_id("SOL-503") is True
assert cola.desencolar().id_solicitud == "SOL-501"
assert cola.desencolar().id_solicitud == "SOL-502"
assert cola.desencolar() is None

print("La cola elimina correctamente el ultimo elemento.")
print("Los elementos restantes conservan su orden.")
print("Resultado: CORRECTO")


# ==========================================
# PRUEBA 4C: ELIMINAR EL UNICO ELEMENTO
# ==========================================

print("\nPRUEBA 4C: ELIMINAR EL UNICO ELEMENTO")

cola = Cola()

cola.encolar(crear_solicitud("SOL-601", "Ana Perez"))

assert cola.consultar_frente().id_solicitud == "SOL-601"
assert cola.eliminar_por_id("SOL-601") is True
assert cola.consultar_frente() is None
assert cola.desencolar() is None

# Comprobamos que la cola pueda volver a utilizarse
# despues de quedar vacia.
cola.encolar(crear_solicitud("SOL-602", "Carlos Gomez"))

assert cola.consultar_frente().id_solicitud == "SOL-602"
assert cola.desencolar().id_solicitud == "SOL-602"
assert cola.consultar_frente() is None

print("La cola queda vacia al eliminar su unico elemento.")
print("La cola puede reutilizarse despues de quedar vacia.")
print("Resultado: CORRECTO")


# ==========================================
# PRUEBA 5: REGISTRO DE SOLICITUDES
# ==========================================

print("\nPRUEBA 5: REGISTRO DE SOLICITUDES")

solicitudes = [
    registrar_solicitud(
        gestion, "SOL-001", "Ana Perez",
        "Estudiante", "Conectividad", "Problema de internet"
    ),
    registrar_solicitud(
        gestion, "SOL-002", "Carlos Gomez",
        "Docente", "Software", "Error en plataforma"
    ),
    registrar_solicitud(
        gestion, "SOL-003", "Laura Martinez",
        "Estudiante", "Equipos", "Equipo no enciende"
    ),
    registrar_solicitud(
        gestion, "SOL-004", "Pedro Ramirez",
        "Administrativo", "Conectividad", "Sin acceso a red"
    )
]

for solicitud in solicitudes:
    assert isinstance(solicitud, Solicitud)

assert len(reportes.listar_solicitudes()) == 4

print("Las cuatro solicitudes fueron registradas.")
print("Resultado: CORRECTO")


# ==========================================
# PRUEBA 5A: CORREO INSTITUCIONAL OPCIONAL
# ==========================================

print("\nPRUEBA 5A: CORREO INSTITUCIONAL OPCIONAL")

# Usamos un gestor independiente para no alterar las demas pruebas
gestion_correo = GestionSolicitudes()

solicitud_con_correo = registrar_solicitud(
    gestion_correo,
    "SOL-COR-001",
    "Maria Lopez",
    "Estudiante",
    "Acceso",
    "No puede ingresar a la plataforma",
    "  maria.lopez@universidad.edu.co  "
)

solicitud_sin_correo = registrar_solicitud(
    gestion_correo,
    "SOL-COR-002",
    "Juan Torres",
    "Docente",
    "Software",
    "Error al abrir el programa"
)

solicitud_correo_vacio = registrar_solicitud(
    gestion_correo,
    "SOL-COR-003",
    "Laura Ruiz",
    "Administrativo",
    "Hardware",
    "El equipo presenta fallas",
    "   "
)

assert isinstance(solicitud_con_correo, Solicitud)
assert solicitud_con_correo.correo_institucional == "maria.lopez@universidad.edu.co"

assert isinstance(solicitud_sin_correo, Solicitud)
assert solicitud_sin_correo.correo_institucional is None

assert isinstance(solicitud_correo_vacio, Solicitud)
assert solicitud_correo_vacio.correo_institucional is None

assert len(ConsultasReportes(gestion_correo).listar_solicitudes()) == 3

print("El correo institucional se almacena sin espacios al inicio o al final.")
print("El registro funciona cuando no se proporciona un correo.")
print("Un correo vacio o con espacios se almacena como None.")
print("Resultado: CORRECTO")


# ==========================================
# PRUEBA 6: REGISTRO DE ID DUPLICADO
# ==========================================

print("\nPRUEBA 6: REGISTRO DE ID DUPLICADO")

resultado = registrar_solicitud(
    gestion, "SOL-001", "Otro usuario",
    "Estudiante", "Software", "Otro problema"
)

assert resultado is False
assert len(reportes.listar_solicitudes()) == 4

print("El sistema rechazo el ID duplicado.")
print("Resultado: CORRECTO")


# ==========================================
# PRUEBA 7: VALIDACION Y BUSQUEDA
# ==========================================

print("\nPRUEBA 7: VALIDACION Y BUSQUEDA")

encontrada = buscar_solicitud(gestion, "SOL-002")

assert encontrada is not None
assert encontrada.solicitante == "Carlos Gomez"

inexistente = buscar_solicitud(gestion, "SOL-999")

assert inexistente is None

try:
    buscar_solicitud(gestion, 123)
    assert False
except TypeError:
    print("El sistema rechazo un identificador que no es texto.")

try:
    buscar_solicitud(gestion, " ")
    assert False
except ValueError:
    print("El sistema rechazo un identificador vacio.")

print("La busqueda funciona correctamente.")
print("Resultado: CORRECTO")


# ==========================================
# PRUEBA 8: CONSULTA POR ESTADO
# ==========================================

print("\nPRUEBA 8: CONSULTA POR ESTADO")

pendientes = reportes.consultar_por_estado("Pendiente")

assert len(pendientes) == 4

try:
    reportes.consultar_por_estado("Estado incorrecto")
    assert False
except ValueError:
    print("El sistema rechazo un estado no permitido.")

try:
    reportes.consultar_por_estado(123)
    assert False
except TypeError:
    print("El sistema rechazo un estado que no es texto.")

print("Solicitudes pendientes encontradas:", len(pendientes))
print("Resultado: CORRECTO")


# ==========================================
# PRUEBA 9: RESTRICCION DE TRANSICIONES
# ==========================================

print("\nPRUEBA 9: RESTRICCION DE TRANSICIONES")

resultado = atencion.cambiar_estado("SOL-003", "En atención")

assert resultado is False
assert gestion.consultar_solicitud("SOL-003").estado == "Pendiente"

print("No se permite saltar el orden FIFO.")
print("Resultado: CORRECTO")


# ==========================================
# PRUEBA 10: CANCELACION DE SOLICITUD
# ==========================================

print("\nPRUEBA 10: CANCELACION DE SOLICITUD PENDIENTE")

resultado = atencion.cancelar_solicitud("SOL-002")

assert resultado is True
assert gestion.consultar_solicitud("SOL-002").estado == "Cancelada"

# Verificamos que la solicitud cancelada ya no este en la cola
assert gestion.cola_pendientes.eliminar_por_id("SOL-002") is False

print("La solicitud fue cancelada correctamente.")
print("La solicitud cancelada ya no esta en la cola.")
print("Resultado: CORRECTO")


# ==========================================
# PRUEBA 11: ATENCION SIGUIENDO FIFO
# ==========================================

print("\nPRUEBA 11: ATENCION SIGUIENDO FIFO")

primera = atencion.atender_siguiente()

assert primera.id_solicitud == "SOL-001"
assert primera.estado == "En atención"

print("Primera solicitud atendida:", primera.id_solicitud)

segunda = atencion.atender_siguiente()

assert segunda.id_solicitud == "SOL-003"
assert segunda.estado == "En atención"

print("Segunda solicitud atendida:", segunda.id_solicitud)

tercera = atencion.atender_siguiente()

assert tercera.id_solicitud == "SOL-004"
assert tercera.estado == "En atención"

print("Tercera solicitud atendida:", tercera.id_solicitud)

assert atencion.atender_siguiente() is None

print("La cola esta vacia y no hay mas solicitudes pendientes.")
print("Resultado: CORRECTO")


# ==========================================
# PRUEBA 12: CAMBIOS DE ESTADO
# ==========================================

print("\nPRUEBA 12: CAMBIOS DE ESTADO")

resultado = atencion.resolver_solicitud("SOL-001")

assert resultado is True
assert gestion.consultar_solicitud("SOL-001").estado == "Resuelta"

print("SOL-001 paso a estado Resuelta.")

resultado = atencion.cancelar_solicitud("SOL-003")

assert resultado is True
assert gestion.consultar_solicitud("SOL-003").estado == "Cancelada"

print("SOL-003 paso a estado Cancelada.")

resultado = atencion.cancelar_solicitud("SOL-001")

assert resultado is False

print("No se permite modificar una solicitud resuelta.")

try:
    atencion.cambiar_estado("SOL-004", "En espera")
    assert False
except ValueError:
    print("El sistema rechazo un estado incorrecto.")

resultado = atencion.resolver_solicitud("SOL-999")

assert resultado is False

print("El sistema rechazo una solicitud inexistente.")
print("Resultado: CORRECTO")


# ==========================================
# PRUEBA 13: LISTADO DE SOLICITUDES
# ==========================================

print("\nPRUEBA 13: LISTADO DE SOLICITUDES")

todas = reportes.listar_solicitudes()

assert len(todas) == 4

reportes.mostrar_solicitudes(todas)

print("Resultado: CORRECTO")


# ==========================================
# PRUEBA 14: MOSTRAR UNA SOLICITUD
# ==========================================

print("\nPRUEBA 14: MOSTRAR UNA SOLICITUD")

solicitud = buscar_solicitud(gestion, "SOL-001")

reportes.mostrar_solicitud(solicitud)

print("Resultado: CORRECTO")


# ==========================================
# PRUEBA 15: MOSTRAR UNA COLECCION VACIA
# ==========================================

print("\nPRUEBA 15: MOSTRAR UNA COLECCION VACIA")

reportes.mostrar_solicitudes([])

print("Resultado: CORRECTO")


# ==========================================
# PRUEBA 16: ESTADISTICAS DEL SISTEMA
# ==========================================

print("\nPRUEBA 16: ESTADISTICAS DEL SISTEMA")

estadisticas = reportes.generar_estadisticas()

assert estadisticas["Total"] == 4
assert estadisticas["Pendiente"] == 0
assert estadisticas["En atención"] == 1
assert estadisticas["Resuelta"] == 1
assert estadisticas["Cancelada"] == 2

reportes.mostrar_estadisticas()

print("Resultado: CORRECTO")


# ==========================================
# PRUEBA 17: CONSULTAS POR ESTADO FINAL
# ==========================================

print("\nPRUEBA 17: CONSULTAS POR ESTADO FINAL")

assert len(reportes.consultar_por_estado("Resuelta")) == 1
assert len(reportes.consultar_por_estado("Cancelada")) == 2
assert len(reportes.consultar_por_estado("En atención")) == 1
assert len(reportes.consultar_por_estado("Pendiente")) == 0

print("Las consultas por estado devuelven los resultados esperados.")
print("Resultado: CORRECTO")


# ==========================================
# RESUMEN FINAL
# ==========================================

print("\n========================================")
print(" TODAS LAS PRUEBAS FINALIZARON")
print("========================================")