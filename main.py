from sistema.gestion_solicitudes import GestionSolicitudes
from sistema.registro import registrar_solicitud, buscar_solicitud
from sistema.atencion import AtencionSolicitudes
from sistema.consultas_reportes import ConsultasReportes


# Creamos los objetos principales del sistema
gestion = GestionSolicitudes()
atencion = AtencionSolicitudes(gestion)
reportes = ConsultasReportes(gestion)


# Muestra las opciones disponibles en el sistema
def mostrar_menu():

    print("\n" + "=" * 45)
    print("       SISTEMA DE SOPORTE TECNICO")
    print("=" * 45)
    print("1. Registrar solicitud")
    print("2. Consultar solicitud por ID")
    print("3. Listar todas las solicitudes")
    print("4. Consultar solicitudes por estado")
    print("5. Atender siguiente solicitud (FIFO)")
    print("6. Resolver solicitud")
    print("7. Cancelar solicitud")
    print("8. Mostrar estadisticas")
    print("9. Salir")
    print("=" * 45)


# Solicita los datos y registra una nueva solicitud
def opcion_registrar():

    print("\n--- REGISTRAR SOLICITUD ---")

    id_solicitud = input("Ingrese el ID: ")
    solicitante = input("Nombre del solicitante: ")
    rol = input("Rol (Estudiante, Docente o Administrativo): ")
    tipo = input("Tipo de solicitud: ")
    descripcion = input("Descripcion del problema: ")

    try:
        solicitud = registrar_solicitud(
            gestion,
            id_solicitud,
            solicitante,
            rol,
            tipo,
            descripcion
        )

        if solicitud is False:
            print("\nError: ya existe una solicitud con ese ID.")
        else:
            print("\nSolicitud registrada correctamente.")
            reportes.mostrar_solicitud(solicitud)

    except (TypeError, ValueError) as error:
        print("\nNo se pudo registrar la solicitud:", error)


# Busca y muestra una solicitud mediante su identificador
def opcion_consultar():

    print("\n--- CONSULTAR SOLICITUD ---")

    id_solicitud = input("Ingrese el ID de la solicitud: ")

    try:
        solicitud = buscar_solicitud(gestion, id_solicitud)

        if solicitud is None:
            print("\nNo se encontro una solicitud con ese ID.")
        else:
            reportes.mostrar_solicitud(solicitud)

    except (TypeError, ValueError) as error:
        print("\nError en la consulta:", error)


# Muestra todas las solicitudes registradas
def opcion_listar():

    print("\n--- LISTADO DE SOLICITUDES ---")

    reportes.mostrar_solicitudes()


# Consulta las solicitudes que tengan un estado determinado
def opcion_consultar_estado():

    print("\n--- CONSULTAR POR ESTADO ---")

    print("1. Pendiente")
    print("2. En atención")
    print("3. Resuelta")
    print("4. Cancelada")

    opcion = input("Seleccione el estado: ")

    estados = {
        "1": "Pendiente",
        "2": "En atención",
        "3": "Resuelta",
        "4": "Cancelada",
    }

    if opcion not in estados:
        print("\nOpcion no valida.")
        return

    solicitudes = reportes.consultar_por_estado(estados[opcion])

    print("\nSolicitudes encontradas:", len(solicitudes))
    reportes.mostrar_solicitudes(solicitudes)


# Atiende la siguiente solicitud pendiente siguiendo el orden FIFO
def opcion_atender():

    print("\n--- ATENDER SIGUIENTE SOLICITUD ---")

    solicitud = atencion.atender_siguiente()

    if solicitud is None:
        print("\nNo hay solicitudes pendientes para atender.")
    else:
        print("\nSolicitud asignada para atencion:")
        reportes.mostrar_solicitud(solicitud)


# Resuelve una solicitud que se encuentre en atencion
def opcion_resolver():

    print("\n--- RESOLVER SOLICITUD ---")

    id_solicitud = input("Ingrese el ID de la solicitud: ")

    try:
        resultado = atencion.resolver_solicitud(id_solicitud)

        if resultado:
            print("\nLa solicitud fue resuelta correctamente.")
        else:
            print("\nNo se pudo resolver la solicitud.")
            print("Verifique que exista y que este en atencion.")

    except (TypeError, ValueError) as error:
        print("\nError:", error)


# Cancela una solicitud que no haya sido cerrada
def opcion_cancelar():

    print("\n--- CANCELAR SOLICITUD ---")

    id_solicitud = input("Ingrese el ID de la solicitud: ")

    try:
        resultado = atencion.cancelar_solicitud(id_solicitud)

        if resultado:
            print("\nLa solicitud fue cancelada correctamente.")
        else:
            print("\nNo se pudo cancelar la solicitud.")
            print("Verifique que exista y que su estado permita cancelarla.")

    except (TypeError, ValueError) as error:
        print("\nError:", error)


# Muestra el resumen general de solicitudes
def opcion_estadisticas():

    print("\n--- ESTADISTICAS ---")

    reportes.mostrar_estadisticas()


# Ejecuta el menu principal del sistema
def ejecutar_sistema():

    while True:

        mostrar_menu()

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            opcion_registrar()

        elif opcion == "2":
            opcion_consultar()

        elif opcion == "3":
            opcion_listar()

        elif opcion == "4":
            opcion_consultar_estado()

        elif opcion == "5":
            opcion_atender()

        elif opcion == "6":
            opcion_resolver()

        elif opcion == "7":
            opcion_cancelar()

        elif opcion == "8":
            opcion_estadisticas()

        elif opcion == "9":
            print("\nGracias por utilizar el sistema.")
            break

        else:
            print("\nOpcion no valida. Intente nuevamente.")


# Punto de entrada del programa
if __name__ == "__main__":
    ejecutar_sistema()
