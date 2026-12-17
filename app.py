
from flask import Flask, render_template, request, jsonify
from datetime import datetime

from sistema.gestion_solicitudes import GestionSolicitudes
from sistema.registro import registrar_solicitud, buscar_solicitud
from sistema.atencion import AtencionSolicitudes
from sistema.consultas_reportes import ConsultasReportes


app = Flask(__name__)


# =====================================================
# INICIALIZACION DEL SISTEMA
# =====================================================

# Creamos una unica instancia del gestor de solicitudes
gestion = GestionSolicitudes()

# Los demas componentes trabajan sobre el mismo gestor
servicio_atencion = AtencionSolicitudes(gestion)
consultas = ConsultasReportes(gestion)


# =====================================================
# ALMACENAMIENTO TEMPORAL DE NOTIFICACIONES
# =====================================================

notificaciones = []


def crear_notificacion(tipo, titulo, mensaje):
    """
    Registra una notificacion temporal en memoria.
    """

    nueva_notificacion = {
        "id": len(notificaciones) + 1,
        "tipo": tipo,
        "titulo": titulo,
        "mensaje": mensaje,
        "fecha_hora": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "leida": False
    }

    notificaciones.insert(0, nueva_notificacion)

    return nueva_notificacion


# =====================================================
# FUNCION AUXILIAR PARA CONVERTIR SOLICITUDES A JSON
# =====================================================

def convertir_solicitud(solicitud):
    return {
        "id_solicitud": solicitud.id_solicitud,
        "fecha_hora": solicitud.fecha_hora,
        "solicitante": solicitud.solicitante,
        "rol_solicitante": solicitud.rol_solicitante,
        "tipo": solicitud.tipo,
        "descripcion": solicitud.descripcion,
        "estado": solicitud.estado,
        "correo_institucional": solicitud.correo_institucional
    }



# =====================================================
# PAGINAS DEL SISTEMA
# =====================================================

@app.route("/")
def inicio():
    return render_template("index.html", pagina="dashboard")


@app.route("/solicitudes")
def solicitudes():
    return render_template("solicitudes.html", pagina="solicitudes")


@app.route("/registrar")
def registrar():
    return render_template("registrar.html", pagina="registrar")


@app.route("/atencion")
def atencion():
    return render_template("atencion.html", pagina="atencion")


@app.route("/reportes")
def reportes():
    return render_template("reportes.html", pagina="reportes")


# =====================================================
# API: REGISTRO DE SOLICITUDES
# =====================================================

@app.route("/api/solicitudes", methods=["POST"])
def api_registrar_solicitud():

    datos = request.get_json(silent=True) or {}

    try:
        # Generamos el identificador consecutivo
        total = consultas.generar_estadisticas()["Total"]
        id_solicitud = f"SOL-{total + 1:03d}"

        # Registramos la solicitud con los datos recibidos
        solicitud = registrar_solicitud(
            gestion,
            id_solicitud,
            datos.get("solicitante"),
            datos.get("rol"),
            datos.get("tipo"),
            datos.get("descripcion"),
            datos.get("correo_institucional")
        )

        if solicitud is False:
            return jsonify({
                "success": False,
                "mensaje": "No fue posible registrar la solicitud."
            }), 409

        # Generamos la notificacion de registro
        crear_notificacion(
            "registro",
            "Nueva solicitud registrada",
            f"La solicitud {solicitud.id_solicitud} fue registrada por {solicitud.solicitante}."
        )

        return jsonify({
            "success": True,
            "mensaje": "Solicitud registrada correctamente.",
            "solicitud": convertir_solicitud(solicitud)
        }), 201

    except (TypeError, ValueError) as error:
        return jsonify({
            "success": False,
            "mensaje": str(error)
        }), 400


# =====================================================
# API: CONSULTAR SOLICITUDES
# =====================================================

@app.route("/api/solicitudes", methods=["GET"])
def api_listar_solicitudes():

    solicitudes = consultas.listar_solicitudes()

    return jsonify([
        convertir_solicitud(solicitud)
        for solicitud in solicitudes
    ])


@app.route("/api/solicitudes/<id_solicitud>", methods=["GET"])
def api_buscar_solicitud(id_solicitud):

    try:
        solicitud = buscar_solicitud(gestion, id_solicitud)

        if solicitud is None:
            return jsonify({
                "success": False,
                "mensaje": "No se encontró la solicitud."
            }), 404

        return jsonify(convertir_solicitud(solicitud))

    except (TypeError, ValueError) as error:
        return jsonify({
            "success": False,
            "mensaje": str(error)
        }), 400


@app.route("/api/solicitudes/estado/<estado>", methods=["GET"])
def api_consultar_por_estado(estado):

    try:
        solicitudes = consultas.consultar_por_estado(estado)

        return jsonify([
            convertir_solicitud(solicitud)
            for solicitud in solicitudes
        ])

    except (TypeError, ValueError) as error:
        return jsonify({
            "success": False,
            "mensaje": str(error)
        }), 400


# =====================================================
# API: ATENCION DE SOLICITUDES
# =====================================================

@app.route("/api/atencion/siguiente", methods=["GET"])
def api_consultar_siguiente():

    solicitud = servicio_atencion.consultar_siguiente()

    if solicitud is None:
        return jsonify({
            "success": True,
            "mensaje": "No hay solicitudes pendientes.",
            "solicitud": None
        })

    return jsonify({
        "success": True,
        "solicitud": convertir_solicitud(solicitud)
    })


@app.route("/api/atencion/siguiente", methods=["POST"])
def api_atender_siguiente():

    solicitud = servicio_atencion.atender_siguiente()

    if solicitud is None:
        return jsonify({
            "success": False,
            "mensaje": "No hay solicitudes pendientes para atender."
        }), 404

    # Generamos la notificacion de inicio de atencion
    crear_notificacion(
        "atencion",
        "Solicitud en atención",
        f"La solicitud {solicitud.id_solicitud} de {solicitud.solicitante} ingresó a atención."
    )

    return jsonify({
        "success": True,
        "mensaje": "La solicitud ingresó a atención.",
        "solicitud": convertir_solicitud(solicitud)
    })


@app.route("/api/solicitudes/<id_solicitud>/resolver", methods=["POST"])
def api_resolver_solicitud(id_solicitud):

    try:
        resultado = servicio_atencion.resolver_solicitud(id_solicitud)

        if not resultado:
            return jsonify({
                "success": False,
                "mensaje": "No se pudo resolver. Verifique el identificador y el estado actual."
            }), 400

        solicitud = buscar_solicitud(gestion, id_solicitud)

        # Generamos la notificacion de resolucion
        crear_notificacion(
            "resolucion",
            "Solicitud resuelta",
            f"La solicitud {solicitud.id_solicitud} de {solicitud.solicitante} fue resuelta."
        )

        return jsonify({
            "success": True,
            "mensaje": "Solicitud resuelta correctamente.",
            "solicitud": convertir_solicitud(solicitud)
        })

    except (TypeError, ValueError) as error:
        return jsonify({
            "success": False,
            "mensaje": str(error)
        }), 400


@app.route("/api/solicitudes/<id_solicitud>/cancelar", methods=["POST"])
def api_cancelar_solicitud(id_solicitud):

    try:
        resultado = servicio_atencion.cancelar_solicitud(id_solicitud)

        if not resultado:
            return jsonify({
                "success": False,
                "mensaje": "No se pudo cancelar. Verifique el identificador y el estado actual."
            }), 400

        solicitud = buscar_solicitud(gestion, id_solicitud)

        # Generamos la notificacion de cancelacion
        crear_notificacion(
            "cancelacion",
            "Solicitud cancelada",
            f"La solicitud {solicitud.id_solicitud} de {solicitud.solicitante} fue cancelada."
        )

        return jsonify({
            "success": True,
            "mensaje": "Solicitud cancelada correctamente.",
            "solicitud": convertir_solicitud(solicitud)
        })

    except (TypeError, ValueError) as error:
        return jsonify({
            "success": False,
            "mensaje": str(error)
        }), 400


# =====================================================
# API: NOTIFICACIONES
# =====================================================

@app.route("/api/notificaciones", methods=["GET"])
def api_listar_notificaciones():

    no_leidas = sum(
        1 for notificacion in notificaciones
        if not notificacion["leida"]
    )

    return jsonify({
        "success": True,
        "notificaciones": notificaciones,
        "no_leidas": no_leidas
    })


@app.route("/api/notificaciones/leer", methods=["POST"])
def api_marcar_notificaciones_leidas():

    for notificacion in notificaciones:
        notificacion["leida"] = True

    return jsonify({
        "success": True,
        "mensaje": "Todas las notificaciones fueron marcadas como leídas."
    })


# =====================================================
# API: ESTADISTICAS Y REPORTES
# =====================================================

@app.route("/api/estadisticas", methods=["GET"])
def api_estadisticas():

    return jsonify(consultas.generar_estadisticas())


# =====================================================
# EJECUCION DE LA APLICACION
# =====================================================

if __name__ == "__main__":
    app.run(debug=True)
