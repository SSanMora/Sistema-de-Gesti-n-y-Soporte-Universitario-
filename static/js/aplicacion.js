document.addEventListener("DOMContentLoaded", () => {

    // ELEMENTOS PRINCIPALES DE LA INTERFAZ
    const sidebar = document.getElementById("sidebar");
    const menuToggle = document.getElementById("menuToggle");
    const todayLabel = document.getElementById("todayLabel");

    // ELEMENTOS DEL DASHBOARD
    const totalCount = document.getElementById("totalCount");
    const pendingCount = document.getElementById("pendingCount");
    const progressCount = document.getElementById("progressCount");
    const resolvedCount = document.getElementById("resolvedCount");
    const cancelledCount = document.getElementById("legendCancelled");

    const donutTotal = document.getElementById("donutTotal");
    const statusDonut = document.getElementById("statusDonut");

    const legendPending = document.getElementById("legendPending");
    const legendProgress = document.getElementById("legendProgress");
    const legendResolved = document.getElementById("legendResolved");

    const recentRequestsBody = document.getElementById("recentRequestsBody");

    // ELEMENTOS DE REPORTES
    const reportTotal = document.getElementById("reportTotal");
    const reportResolved = document.getElementById("reportResolved");
    const reportPending = document.getElementById("reportPending");
    const reportCancelled = document.getElementById("reportCancelled");

    const categoryHardware = document.getElementById("categoryHardware");
    const categorySoftware = document.getElementById("categorySoftware");
    const categoryConnectivity = document.getElementById("categoryConnectivity");
    const categoryAccess = document.getElementById("categoryAccess");
    const categoryOther = document.getElementById("categoryOther");

    const percentageResolved = document.getElementById("percentageResolved");
    const percentagePending = document.getElementById("percentagePending");
    const percentageProgress = document.getElementById("percentageProgress");

    // MOSTRAR LA FECHA ACTUAL
    if (todayLabel) {
        const fechaActual = new Date();

        const formatoFecha = new Intl.DateTimeFormat("es-CO", {
            weekday: "long",
            day: "numeric",
            month: "long",
            year: "numeric"
        });

        const fechaFormateada = formatoFecha.format(fechaActual);

        todayLabel.textContent =
            fechaFormateada.charAt(0).toUpperCase() +
            fechaFormateada.slice(1);
    }

    // ABRIR Y CERRAR EL MENÚ LATERAL
    if (menuToggle && sidebar) {
        menuToggle.addEventListener("click", () => {
            sidebar.classList.toggle("open");
        });

        // Cerrar el menú al seleccionar una opción
        const enlacesMenu = sidebar.querySelectorAll(".side-nav a");

        enlacesMenu.forEach((enlace) => {
            enlace.addEventListener("click", () => {
                sidebar.classList.remove("open");
            });
        });

        // Cerrar el menú al hacer clic fuera de él
        document.addEventListener("click", (evento) => {
            const clicEnMenu = sidebar.contains(evento.target);
            const clicEnBoton = menuToggle.contains(evento.target);

            if (!clicEnMenu && !clicEnBoton) {
                sidebar.classList.remove("open");
            }
        });
    }

    // IDENTIFICAR SI ESTAMOS EN EL DASHBOARD O EN REPORTES
    const esDashboard = totalCount !== null || recentRequestsBody !== null;
    const esReportes = reportTotal !== null;

    if (esDashboard || esReportes) {
        cargarInformacion();
    }

    // CONSULTAR ESTADÍSTICAS Y SOLICITUDES
    async function cargarInformacion() {
        try {
            const [respuestaEstadisticas, respuestaSolicitudes] =
                await Promise.all([
                    fetch("/api/estadisticas"),
                    fetch("/api/solicitudes")
                ]);

            if (!respuestaEstadisticas.ok || !respuestaSolicitudes.ok) {
                throw new Error("No fue posible consultar la información del sistema.");
            }

            const estadisticas = await respuestaEstadisticas.json();
            const solicitudes = await respuestaSolicitudes.json();

            // Actualizar información del dashboard
            if (esDashboard) {
                mostrarEstadisticasDashboard(estadisticas);
                mostrarSolicitudesRecientes(solicitudes);
            }

            // Actualizar información de reportes
            if (esReportes) {
                mostrarReportes(estadisticas, solicitudes);
            }

        } catch (error) {
            console.error("Error al cargar la información:", error);

            if (recentRequestsBody) {
                mostrarErrorTabla();
            }
        }
    }

    // ACTUALIZAR LOS INDICADORES DEL DASHBOARD
    function mostrarEstadisticasDashboard(datos) {
        const total = datos["Total"] || 0;
        const pendientes = datos["Pendiente"] || 0;
        const enAtencion = datos["En atención"] || 0;
        const resueltas = datos["Resuelta"] || 0;
        const canceladas = datos["Cancelada"] || 0;

        if (totalCount) {
            totalCount.textContent = total;
        }

        if (pendingCount) {
            pendingCount.textContent = pendientes;
        }

        if (progressCount) {
            progressCount.textContent = enAtencion;
        }

        if (resolvedCount) {
            resolvedCount.textContent = resueltas;
        }

        if (cancelledCount) {
            cancelledCount.textContent = canceladas;
        }

        if (donutTotal) {
            donutTotal.textContent = total;
        }

        // Actualizar los valores de la leyenda
        if (legendPending) {
            legendPending.textContent = pendientes;
        }

        if (legendProgress) {
            legendProgress.textContent = enAtencion;
        }

        if (legendResolved) {
            legendResolved.textContent = resueltas;
        }

        // Actualizar la distribución del gráfico circular
        if (statusDonut) {
            if (total === 0) {
                statusDonut.style.background =
                    "conic-gradient(#E5E7EB 0% 100%)";
            } else {
                const porcentajePendiente = (pendientes / total) * 100;
                const porcentajeAtencion = (enAtencion / total) * 100;
                const porcentajeResuelta = (resueltas / total) * 100;

                const limitePendiente = porcentajePendiente;
                const limiteAtencion =
                    limitePendiente + porcentajeAtencion;

                const limiteResuelta =
                    limiteAtencion + porcentajeResuelta;

                statusDonut.style.background = `
                    conic-gradient(
                        #F59E0B 0% ${limitePendiente}%,
                        #3B82F6 ${limitePendiente}% ${limiteAtencion}%,
                        #22C55E ${limiteAtencion}% ${limiteResuelta}%,
                        #EF4444 ${limiteResuelta}% 100%
                    )
                `;
            }
        }
    }

    // MOSTRAR LAS ÚLTIMAS SOLICITUDES REGISTRADAS
    function mostrarSolicitudesRecientes(solicitudes) {
        if (!recentRequestsBody) {
            return;
        }

        recentRequestsBody.replaceChildren();

        if (solicitudes.length === 0) {
            const fila = document.createElement("tr");
            const celda = document.createElement("td");

            celda.colSpan = 5;
            celda.textContent = "Todavía no hay solicitudes registradas.";

            fila.appendChild(celda);
            recentRequestsBody.appendChild(fila);

            return;
        }

        // Obtener las últimas cinco solicitudes
        const recientes = solicitudes.slice(-5).reverse();

        recientes.forEach((solicitud) => {
            const fila = document.createElement("tr");

            // Identificador
            const celdaId = document.createElement("td");
            celdaId.className = "id-cell";
            celdaId.textContent = `#${solicitud.id_solicitud}`;

            // Solicitante y rol
            const celdaSolicitante = document.createElement("td");

            const nombre = document.createElement("strong");
            nombre.textContent = solicitud.solicitante;

            const rol = document.createElement("small");
            rol.textContent = solicitud.rol_solicitante;

            celdaSolicitante.appendChild(nombre);
            celdaSolicitante.appendChild(rol);

            // Tipo
            const celdaTipo = document.createElement("td");
            celdaTipo.textContent = solicitud.tipo;

            // Fecha
            const celdaFecha = document.createElement("td");
            celdaFecha.textContent = formatearFecha(solicitud.fecha_hora);

            // Estado
            const celdaEstado = document.createElement("td");
            const etiquetaEstado = document.createElement("span");

            etiquetaEstado.className =
                `status ${obtenerClaseEstado(solicitud.estado)}`;

            etiquetaEstado.textContent = solicitud.estado;

            celdaEstado.appendChild(etiquetaEstado);

            // Agregar celdas a la fila
            fila.appendChild(celdaId);
            fila.appendChild(celdaSolicitante);
            fila.appendChild(celdaTipo);
            fila.appendChild(celdaFecha);
            fila.appendChild(celdaEstado);

            recentRequestsBody.appendChild(fila);
        });
    }

    // ACTUALIZAR LOS REPORTES
    function mostrarReportes(estadisticas, solicitudes) {
        const total = estadisticas["Total"] || 0;
        const pendientes = estadisticas["Pendiente"] || 0;
        const enAtencion = estadisticas["En atención"] || 0;
        const resueltas = estadisticas["Resuelta"] || 0;
        const canceladas = estadisticas["Cancelada"] || 0;

        // Indicadores principales
        actualizarTexto("reportTotal", total);
        actualizarTexto("reportResolved", resueltas);
        actualizarTexto("reportPending", pendientes);
        actualizarTexto("reportCancelled", canceladas);

        // Contar solicitudes por categoría
        const categorias = {
            "Hardware": 0,
            "Software": 0,
            "Conectividad": 0,
            "Acceso": 0,
            "Otro": 0
        };

        solicitudes.forEach((solicitud) => {
            if (Object.prototype.hasOwnProperty.call(categorias, solicitud.tipo)) {
                categorias[solicitud.tipo]++;
            }
        });

        actualizarTexto("categoryHardware", categorias["Hardware"]);
        actualizarTexto("categorySoftware", categorias["Software"]);
        actualizarTexto("categoryConnectivity", categorias["Conectividad"]);
        actualizarTexto("categoryAccess", categorias["Acceso"]);
        actualizarTexto("categoryOther", categorias["Otro"]);

        // Actualizar barras de distribución por estado
        actualizarBarra("Pending", pendientes, total);
        actualizarBarra("Progress", enAtencion, total);
        actualizarBarra("Resolved", resueltas, total);
        actualizarBarra("Cancelled", canceladas, total);

        // Calcular porcentajes
        actualizarTexto(
            "percentageResolved",
            calcularPorcentaje(resueltas, total)
        );

        actualizarTexto(
            "percentagePending",
            calcularPorcentaje(pendientes, total)
        );

        actualizarTexto(
            "percentageProgress",
            calcularPorcentaje(enAtencion, total)
        );
    }

    // ACTUALIZAR UN TEXTO SI EL ELEMENTO EXISTE
    function actualizarTexto(id, valor) {
        const elemento = document.getElementById(id);

        if (elemento) {
            elemento.textContent = valor;
        }
    }

    // ACTUALIZAR UNA BARRA DE ESTADÍSTICAS
    function actualizarBarra(nombre, cantidad, total) {
        const contador = document.getElementById(`bar${nombre}Count`);
        const barra = document.getElementById(`bar${nombre}`);

        const porcentaje = total > 0
            ? (cantidad / total) * 100
            : 0;

        if (contador) {
            contador.textContent = cantidad;
        }

        if (barra) {
            barra.style.width = `${porcentaje}%`;
        }
    }

    // CALCULAR PORCENTAJE
    function calcularPorcentaje(cantidad, total) {
        if (total === 0) {
            return "0 %";
        }

        return `${((cantidad / total) * 100).toFixed(1)} %`;
    }

    // FORMATEAR FECHA
    function formatearFecha(fechaHora) {
        if (!fechaHora) {
            return "";
        }

        const partes = fechaHora.split(" ");
        const fecha = partes[0].split("-");

        if (fecha.length !== 3) {
            return fechaHora;
        }

        return `${fecha[2]}/${fecha[1]}/${fecha[0]}`;
    }

    // OBTENER CLASE CSS SEGÚN EL ESTADO
    function obtenerClaseEstado(estado) {
        const clases = {
            "Pendiente": "pending",
            "En atención": "progress",
            "Resuelta": "resolved",
            "Cancelada": "cancelled"
        };

        return clases[estado] || "";
    }

    // MOSTRAR ERROR EN LA TABLA
    function mostrarErrorTabla() {
        recentRequestsBody.replaceChildren();

        const fila = document.createElement("tr");
        const celda = document.createElement("td");

        celda.colSpan = 5;
        celda.textContent =
            "No fue posible cargar las solicitudes. Verifica el servidor.";

        fila.appendChild(celda);
        recentRequestsBody.appendChild(fila);
    }

    
    // ==========================================
    // SISTEMA DE NOTIFICACIONES
    // ==========================================

    const notificationButton = document.getElementById("notificationButton");
    const notificationPanel = document.getElementById("notificationPanel");
    const notificationBadge = document.getElementById("notificationBadge");
    const notificationCount = document.getElementById("notificationCount");
    const notificationList = document.getElementById("notificationList");
    const markAllReadButton = document.getElementById("markAllReadButton");

    // Consultar las notificaciones registradas en Flask
    async function cargarNotificaciones() {
        if (!notificationList) {
            return;
        }

        try {
            const respuesta = await fetch("/api/notificaciones");

            if (!respuesta.ok) {
                throw new Error("No fue posible consultar las notificaciones.");
            }

            const datos = await respuesta.json();

            mostrarNotificaciones(datos.notificaciones || []);
            actualizarContadorNotificaciones(datos.no_leidas || 0);

        } catch (error) {
            console.error("Error al cargar las notificaciones:", error);

            notificationList.replaceChildren();

            const mensaje = document.createElement("p");
            mensaje.className = "notification-empty";
            mensaje.textContent = "No fue posible cargar las notificaciones.";

            notificationList.appendChild(mensaje);
        }
    }

    // Mostrar las notificaciones en el panel
    function mostrarNotificaciones(notificaciones) {
        if (!notificationList) {
            return;
        }

        notificationList.replaceChildren();

        if (notificaciones.length === 0) {
            const mensaje = document.createElement("p");
            mensaje.className = "notification-empty";
            mensaje.textContent = "No tienes notificaciones.";

            notificationList.appendChild(mensaje);

            if (markAllReadButton) {
                markAllReadButton.disabled = true;
            }

            return;
        }

        notificaciones.forEach((notificacion) => {
            const elemento = document.createElement("div");
            elemento.className = "notification-item";

            if (!notificacion.leida) {
                elemento.classList.add("notification-unread");
            }

            const encabezado = document.createElement("div");
            encabezado.className = "notification-item-header";

            const titulo = document.createElement("strong");
            titulo.className = "notification-item-title";
            titulo.textContent = notificacion.titulo;

            const indicador = document.createElement("span");
            indicador.className = "notification-item-indicator";

            if (!notificacion.leida) {
                indicador.textContent = "Nueva";
            }

            encabezado.appendChild(titulo);
            encabezado.appendChild(indicador);

            const mensaje = document.createElement("p");
            mensaje.className = "notification-item-message";
            mensaje.textContent = notificacion.mensaje;

            const fecha = document.createElement("small");
            fecha.className = "notification-item-date";
            fecha.textContent = formatearFechaNotificacion(
                notificacion.fecha_hora
            );

            elemento.appendChild(encabezado);
            elemento.appendChild(mensaje);
            elemento.appendChild(fecha);

            notificationList.appendChild(elemento);
        });

        if (markAllReadButton) {
            markAllReadButton.disabled =
                !notificaciones.some((notificacion) => !notificacion.leida);
        }
    }

    // Actualizar el contador de notificaciones no leídas
    function actualizarContadorNotificaciones(cantidad) {
        if (!notificationBadge || !notificationCount) {
            return;
        }

        const total = Math.max(0, Number(cantidad) || 0);

        notificationBadge.textContent = total > 99 ? "99+" : total;
        notificationBadge.hidden = total === 0;

        notificationCount.textContent = total === 0
            ? "No tienes notificaciones nuevas"
            : `${total} notificación${total === 1 ? "" : "es"} sin leer`;
    }

    // Formatear la fecha de cada notificación
    function formatearFechaNotificacion(fechaHora) {
        if (!fechaHora) {
            return "";
        }

        const fecha = new Date(fechaHora.replace(" ", "T"));

        if (Number.isNaN(fecha.getTime())) {
            return fechaHora;
        }

        return new Intl.DateTimeFormat("es-CO", {
            day: "2-digit",
            month: "2-digit",
            year: "numeric",
            hour: "2-digit",
            minute: "2-digit"
        }).format(fecha);
    }

    // Marcar todas las notificaciones como leídas
    async function marcarTodasComoLeidas() {
        if (!markAllReadButton) {
            return;
        }

        markAllReadButton.disabled = true;

        try {
            const respuesta = await fetch("/api/notificaciones/leer", {
                method: "POST"
            });

            const datos = await respuesta.json();

            if (!respuesta.ok || !datos.success) {
                throw new Error(
                    datos.message || "No fue posible marcar las notificaciones."
                );
            }

            // Consultar nuevamente para actualizar el panel
            await cargarNotificaciones();

        } catch (error) {
            console.error("Error al marcar las notificaciones:", error);
            alert(error.message || "Ocurrió un error al actualizar las notificaciones.");

            markAllReadButton.disabled = false;
        }
    }

    // Abrir y cerrar el panel de notificaciones
    if (notificationButton && notificationPanel) {

        notificationButton.addEventListener("click", () => {
            const estaAbierto = !notificationPanel.hidden;

            notificationPanel.hidden = estaAbierto;

            notificationButton.setAttribute(
                "aria-expanded",
                String(!estaAbierto)
            );

            // Actualizar la información cada vez que se abre el panel
            if (!estaAbierto) {
                cargarNotificaciones();
            }
        });

        // Cerrar al hacer clic fuera del panel
        document.addEventListener("click", (evento) => {
            const clicEnBoton = notificationButton.contains(evento.target);
            const clicEnPanel = notificationPanel.contains(evento.target);

            if (!clicEnBoton && !clicEnPanel) {
                notificationPanel.hidden = true;
                notificationButton.setAttribute("aria-expanded", "false");
            }
        });

        // Cerrar al presionar Escape
        document.addEventListener("keydown", (evento) => {
            if (evento.key === "Escape") {
                notificationPanel.hidden = true;
                notificationButton.setAttribute("aria-expanded", "false");
            }
        });
    }

    // Evento del botón para marcar todas como leídas
    if (markAllReadButton) {
        markAllReadButton.addEventListener("click", marcarTodasComoLeidas);
    }

    // Cargar las notificaciones al iniciar la aplicación
    cargarNotificaciones();

});