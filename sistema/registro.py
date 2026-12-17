# Funciones para registrar y buscar solicitudes en el gestor existente
from datetime import datetime
from modelos.solicitud import Solicitud
from sistema.gestion_solicitudes import GestionSolicitudes


# Validamos que los datos recibidos para registrar una solicitud sean correctos
def validar_datos(
    id_solicitud, solicitante, rol_solicitante, tipo, descripcion,
    correo_institucional=None
):

    # Organizamos los campos obligatorios para recorrerlos y validarlos
    campos = (
        ("id_solicitud", id_solicitud),
        ("solicitante", solicitante),
        ("rol_solicitante", rol_solicitante),
        ("tipo", tipo),
        ("descripcion", descripcion),
    )

    # Revisamos que cada campo obligatorio sea texto y no este vacio
    for nombre, valor in campos:
        if not isinstance(valor, str):
            raise TypeError(f"El campo '{nombre}' debe ser texto.")
        if not valor.strip():
            raise ValueError(f"El campo '{nombre}' es obligatorio y no puede estar vacio.")

    # Validamos el correo solamente cuando el usuario lo proporciona
    if correo_institucional is not None:
        if not isinstance(correo_institucional, str):
            raise TypeError("El correo institucional debe ser texto.")

    return True


# Registramos una nueva solicitud en el gestor
def registrar_solicitud(
    gestion, id_solicitud, solicitante, rol_solicitante, tipo, descripcion,
    correo_institucional=None
):

    # Verificamos que el gestor recibido sea del tipo correcto
    if not isinstance(gestion, GestionSolicitudes):
        raise TypeError("'gestion' debe ser una instancia de GestionSolicitudes.")

    # Validamos los datos antes de crear la solicitud
    validar_datos(
        id_solicitud, solicitante, rol_solicitante, tipo, descripcion,
        correo_institucional
    )

    # Limpiamos los espacios innecesarios de los campos recibidos
    id_limpio = id_solicitud.strip()
    solicitante_limpio = solicitante.strip()
    rol_limpio = rol_solicitante.strip()
    tipo_limpio = tipo.strip()
    descripcion_limpia = descripcion.strip()

    # Limpiamos el correo si fue proporcionado
    correo_limpio = (
        correo_institucional.strip()
        if correo_institucional and correo_institucional.strip()
        else None
    )

    # Obtenemos la fecha y hora actual del registro
    fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M")

    # Creamos el objeto que representa la nueva solicitud
    solicitud = Solicitud(
        id_limpio,
        fecha_hora,
        solicitante_limpio,
        rol_limpio,
        tipo_limpio,
        descripcion_limpia,
        "Pendiente",
        correo_limpio,
    )

    # Intentamos guardar la solicitud en el gestor
    if not gestion.registrar_solicitud(solicitud):
        return False

    return solicitud


# Buscamos una solicitud utilizando su identificador
def buscar_solicitud(gestion, id_solicitud):

    # Verificamos que el gestor recibido sea del tipo correcto
    if not isinstance(gestion, GestionSolicitudes):
        raise TypeError("'gestion' debe ser una instancia de GestionSolicitudes.")

    # Validamos que el identificador sea texto
    if not isinstance(id_solicitud, str):
        raise TypeError("El identificador debe ser texto.")

    # Verificamos que el identificador no este vacio
    if not id_solicitud.strip():
        raise ValueError("El identificador es obligatorio y no puede estar vacio.")

    # Consultamos la solicitud en el gestor y devolvemos el resultado
    return gestion.consultar_solicitud(id_solicitud.strip())
