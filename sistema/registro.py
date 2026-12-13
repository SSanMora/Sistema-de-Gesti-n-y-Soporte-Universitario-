#Funciones para registrar y buscar solicitudes en el gestor existente."""

from datetime import datetime
from modelos.solicitud import Solicitud
from sistema.gestion_solicitudes import GestionSolicitudes


def validar_datos(id_solicitud, solicitante, rol_solicitante, tipo, descripcion):
   
    
    campos = (
        ("id_solicitud", id_solicitud),
        ("solicitante", solicitante),
        ("rol_solicitante", rol_solicitante),
        ("tipo", tipo),
        ("descripcion", descripcion),
    )



    for nombre, valor in campos:
        if not isinstance(valor, str):
            raise TypeError(f"El campo '{nombre}' debe ser texto.")
        if not valor.strip():
            raise ValueError(f"El campo '{nombre}' es obligatorio y no puede estar vacío.")

    return True


def registrar_solicitud(
    gestion, id_solicitud, solicitante, rol_solicitante, tipo, descripcion
):
   
    if not isinstance(gestion, GestionSolicitudes):
        raise TypeError("'gestion' debe ser una instancia de GestionSolicitudes.")

    validar_datos(id_solicitud, solicitante, rol_solicitante, tipo, descripcion)


    id_limpio = id_solicitud.strip()
    solicitante_limpio = solicitante.strip()
    rol_limpio = rol_solicitante.strip()
    tipo_limpio = tipo.strip()
    descripcion_limpia = descripcion.strip()

   
    fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M")
    solicitud = Solicitud(
        id_limpio,
        fecha_hora,
        solicitante_limpio,
        rol_limpio,
        tipo_limpio,
        descripcion_limpia,
        "Pendiente",
    )

  
    if not gestion.registrar_solicitud(solicitud):
        return False

    return solicitud


def buscar_solicitud(gestion, id_solicitud):
    
    if not isinstance(gestion, GestionSolicitudes):
        raise TypeError("'gestion' debe ser una instancia de GestionSolicitudes.")
    if not isinstance(id_solicitud, str):
        raise TypeError("El identificador debe ser texto.")
    if not id_solicitud.strip():
        raise ValueError("El identificador es obligatorio y no puede estar vacío.")

    return gestion.consultar_solicitud(id_solicitud.strip())
