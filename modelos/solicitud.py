# Aqui crearemos una clase que represente la solicitud del soporte tecnico
# Esta sera realizada por un usuario de la universidad

class Solicitud:

    # Inicializamos una nueva solicitud con la informacion recibida
    def __init__(self, id_solicitud, fecha_hora, solicitante,
                 rol_solicitante, tipo, descripcion, estado,
                 correo_institucional=None):

        # Identificador unico de la solicitud
        self.id_solicitud = id_solicitud

        # Fecha y hora en que se registro la solicitud
        self.fecha_hora = fecha_hora

        # Nombre de la persona que solicita el soporte
        self.solicitante = solicitante

        # Rol del solicitante: estudiante, docente o personal administrativo
        self.rol_solicitante = rol_solicitante

        # Categoria del problema que requiere atencion
        self.tipo = tipo

        # Explicacion breve del problema reportado
        self.descripcion = descripcion

        # Estado actual de la solicitud
        self.estado = estado

        # Correo institucional del solicitante (opcional)
        self.correo_institucional = correo_institucional
