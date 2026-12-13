
# Importamos las clases necesarias
from modelos.solicitud import Solicitud
from sistema.gestion_solicitudes import GestionSolicitudes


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