
# Importamos las clases necesarias
from modelos.solicitud import Solicitud
from sistema.gestion_solicitudes import GestionSolicitudes
from sistema.registro import buscar_solicitud, registrar_solicitud


# Creamos el gestor de solicitudes
gestion = GestionSolicitudes()


# Registramos solicitudes de prueba
solicitudes = [
    Solicitud(
        "SOL-001", "2026-12-13 14:00", "Ana Perez",
        "Estudiante", "Conectividad", "Problema de internet", "Pendiente"
    ),
    Solicitud(
        "SOL-002", "2026-12-13 14:10", "Carlos Gomez",
        "Docente", "Equipos", "Problema de computador", "Pendiente"
    ),
    Solicitud(
        "SOL-003", "2026-12-13 14:20", "Laura",
        "Estudiante", "Software", "Error en plataforma", "Pendiente"
    )
]


# Agregamos las solicitudes al sistema
for solicitud in solicitudes:
    gestion.registrar_solicitud(solicitud)


# Consultamos las solicitudes pendientes
pendientes = gestion.consultar_por_estado("Pendiente")

print("SOLICITUDES PENDIENTES")

for solicitud in pendientes:
    print(solicitud.id_solicitud, "-", solicitud.solicitante)


# Consultamos todas las solicitudes registradas
todas = gestion.listar_solicitudes()

print("\nTODAS LAS SOLICITUDES")

for solicitud in todas:
    print(
        solicitud.id_solicitud,
        "-",
        solicitud.solicitante,
        "-",
        solicitud.estado
    )

# Consultamos las estadísticas del sistema
estadisticas = gestion.generar_estadisticas()

print("\nESTADISTICAS DEL SISTEMA")

for estado, cantidad in estadisticas.items():
    print(estado, ":", cantidad)

    #nuevo

# Pruebas manuales del módulo sistema/registro.py
def ejecutar_pruebas_registro():
    print("\nPRUEBAS DE REGISTRO Y BÚSQUEDA")
    gestor_pruebas = GestionSolicitudes()

    assert buscar_solicitud(gestor_pruebas, "SOL-PRUEBA-001") is None
.
    primera = registrar_solicitud(
        gestor_pruebas,
        " SOL-PRUEBA-001 ",
        " Ana Pérez ",
        "Estudiante",
        "Conectividad",
        "No puedo conectarme a la red",
    )
    assert isinstance(primera, Solicitud)
    assert primera.id_solicitud == "SOL-PRUEBA-001"
    assert primera.solicitante == "Ana Pérez"
    assert primera.estado == "Pendiente"
    assert buscar_solicitud(gestor_pruebas, "SOL-PRUEBA-001") is primera

    segunda = registrar_solicitud(
        gestor_pruebas,
        "SOL-PRUEBA-002",
        "Luis Gómez",
        "Docente",
        "Equipos",
        "El computador no enciende",
    )
    assert isinstance(segunda, Solicitud)
    assert len(gestor_pruebas.listar_solicitudes()) == 2

    cantidad_antes = len(gestor_pruebas.listar_solicitudes())
    assert registrar_solicitud(
        gestor_pruebas,
        "SOL-PRUEBA-001",
        "Otra persona",
        "Estudiante",
        "Software",
        "Descripción de prueba",
    ) is False
    assert len(gestor_pruebas.listar_solicitudes()) == cantidad_antes

    try:
        registrar_solicitud(
            gestor_pruebas, "SOL-PRUEBA-003", "   ", "Estudiante",
            "Software", "Descripción de prueba"
        )
    except ValueError:
        pass
    else:
        raise AssertionError("Se esperaba ValueError para un campo vacío.")
    assert len(gestor_pruebas.listar_solicitudes()) == cantidad_antes


    try:
        registrar_solicitud(
            gestor_pruebas, "SOL-PRUEBA-003", "María", "Estudiante",
            "Software", 123
        )
    except TypeError:
        pass
    else:
        raise AssertionError("Se esperaba TypeError para una descripción numérica.")
    assert len(gestor_pruebas.listar_solicitudes()) == cantidad_antes

    # Una búsqueda inexistente devuelve None; las pendientes entran a la cola.
    assert buscar_solicitud(gestor_pruebas, "SOL-INEXISTENTE") is None
    assert gestor_pruebas.cola_pendientes.consultar_frente() is primera

    print("Todas las pruebas de registro y búsqueda pasaron.")


ejecutar_pruebas_registro()
