document.addEventListener("DOMContentLoaded", () => {
    const searchInput = document.getElementById("searchInput");
    const statusFilter = document.getElementById("statusFilter");
    const typeFilter = document.getElementById("typeFilter");
    const requestsBody = document.getElementById("requestsBody");
    const tableCount = document.getElementById("tableCount");

    // Verificar que la tabla exista en la pagina
    if (!requestsBody) {
        return;
    }

    // Almacenar las solicitudes recibidas desde Flask
    let solicitudes = [];

    // Clases CSS para cada estado
    const clasesEstado = {
        "Pendiente": "pending",
        "En atención": "progress",
        "Resuelta": "resolved",
        "Cancelada": "cancelled"
    };

    // Crear una celda de forma segura
    function crearCelda(texto, clase = "") {
        const celda = document.createElement("td");
        celda.textContent = texto || "";

        if (clase) {
            celda.className = clase;
        }

        return celda;
    }

    // Formatear la fecha recibida desde Python
    function formatearFecha(fechaHora) {
        if (!fechaHora) {
            return "";
        }

        const partes = fechaHora.split(" ");
        const fecha = partes[0].split("-");

        if (fecha.length !== 3) {
            return fechaHora;
        }

        return `${fecha[2]}/${fecha[1]}/${fecha[0]} ${partes[1] || ""}`.trim();
    }

    // Mostrar las solicitudes en la tabla
    function mostrarSolicitudes(lista) {
        requestsBody.replaceChildren();

        if (lista.length === 0) {
            const fila = document.createElement("tr");
            const celda = document.createElement("td");

            celda.colSpan = 8;
            celda.textContent = "No se encontraron solicitudes.";
            celda.className = "empty-message";

            fila.appendChild(celda);
            requestsBody.appendChild(fila);
            return;
        }

        lista.forEach((solicitud) => {
            const fila = document.createElement("tr");

            fila.dataset.status = solicitud.estado || "";
            fila.dataset.type = solicitud.tipo || "";

            // Identificador
            fila.appendChild(
                crearCelda(`#${solicitud.id_solicitud}`, "id-cell")
            );

            // Solicitante y rol
            const celdaSolicitante = document.createElement("td");

            const nombre = document.createElement("strong");
            nombre.textContent = solicitud.solicitante || "";

            const rol = document.createElement("small");
            rol.textContent = solicitud.rol_solicitante || "";

            celdaSolicitante.appendChild(nombre);
            celdaSolicitante.appendChild(rol);

            fila.appendChild(celdaSolicitante);

            // Correo institucional
            fila.appendChild(
                crearCelda(solicitud.correo_institucional || "No registrado")
            );

            // Tipo de solicitud
            fila.appendChild(crearCelda(solicitud.tipo));

            // Descripcion
            fila.appendChild(crearCelda(solicitud.descripcion));

            // Fecha de registro
            fila.appendChild(
                crearCelda(formatearFecha(solicitud.fecha_hora))
            );

            // Estado
            const celdaEstado = document.createElement("td");
            const etiquetaEstado = document.createElement("span");

            etiquetaEstado.className =
                `status ${clasesEstado[solicitud.estado] || ""}`;

            etiquetaEstado.textContent = solicitud.estado || "";

            celdaEstado.appendChild(etiquetaEstado);
            fila.appendChild(celdaEstado);

            // Acciones
            const celdaAcciones = document.createElement("td");

            if (
                solicitud.estado === "Pendiente" ||
                solicitud.estado === "En atención"
            ) {
                const botonCancelar = document.createElement("button");

                botonCancelar.type = "button";
                botonCancelar.className = "btn btn-danger";
                botonCancelar.textContent = "Cancelar";
                botonCancelar.dataset.id = solicitud.id_solicitud;

                botonCancelar.addEventListener("click", () => {
                    cancelarSolicitud(
                        solicitud.id_solicitud,
                        botonCancelar
                    );
                });

                celdaAcciones.appendChild(botonCancelar);

            } else {
                celdaAcciones.textContent = "—";
            }

            fila.appendChild(celdaAcciones);

            requestsBody.appendChild(fila);
        });
    }

    // Aplicar los filtros seleccionados
    function filtrarSolicitudes() {
        const textoBusqueda = searchInput
            ? searchInput.value.trim().toLowerCase()
            : "";

        const estadoSeleccionado = statusFilter
            ? statusFilter.value.toLowerCase()
            : "";

        const tipoSeleccionado = typeFilter
            ? typeFilter.value.toLowerCase()
            : "";

        const solicitudesFiltradas = solicitudes.filter((solicitud) => {
            const contenido = [
                solicitud.id_solicitud,
                solicitud.solicitante,
                solicitud.rol_solicitante,
                solicitud.correo_institucional,
                solicitud.tipo,
                solicitud.descripcion,
                solicitud.fecha_hora,
                solicitud.estado
            ].join(" ").toLowerCase();

            const coincideTexto = contenido.includes(textoBusqueda);

            const coincideEstado =
                estadoSeleccionado === "" ||
                (solicitud.estado || "").toLowerCase() === estadoSeleccionado;

            const coincideTipo =
                tipoSeleccionado === "" ||
                (solicitud.tipo || "").toLowerCase() === tipoSeleccionado;

            return coincideTexto && coincideEstado && coincideTipo;
        });

        mostrarSolicitudes(solicitudesFiltradas);

        if (tableCount) {
            tableCount.textContent =
                `Mostrando ${solicitudesFiltradas.length} de ${solicitudes.length} solicitudes`;
        }
    }

    // Cancelar una solicitud desde la interfaz
    async function cancelarSolicitud(idSolicitud, boton) {

        const confirmar = window.confirm(
            `¿Estás seguro de que deseas cancelar la solicitud ${idSolicitud}?`
        );

        if (!confirmar) {
            return;
        }

        boton.disabled = true;
        boton.textContent = "Cancelando...";

        try {
            const respuesta = await fetch(
                `/api/solicitudes/${encodeURIComponent(idSolicitud)}/cancelar`,
                {
                    method: "POST"
                }
            );

            const resultado = await respuesta.json();

            if (!respuesta.ok || !resultado.success) {
                throw new Error(
                    resultado.mensaje || "No fue posible cancelar la solicitud."
                );
            }

            window.alert(resultado.mensaje);

            // Actualizar el listado con el nuevo estado
            await cargarSolicitudes();

        } catch (error) {
            console.error("Error al cancelar la solicitud:", error);

            window.alert(error.message);

            boton.disabled = false;
            boton.textContent = "Cancelar";
        }
    }

    // Consultar las solicitudes al servidor Flask
    async function cargarSolicitudes() {
        if (tableCount) {
            tableCount.textContent = "Cargando solicitudes...";
        }

        try {
            const respuesta = await fetch("/api/solicitudes");

            if (!respuesta.ok) {
                throw new Error("No fue posible consultar las solicitudes.");
            }

            solicitudes = await respuesta.json();

            filtrarSolicitudes();

        } catch (error) {
            console.error("Error al cargar las solicitudes:", error);

            requestsBody.replaceChildren();

            const fila = document.createElement("tr");
            const celda = document.createElement("td");

            celda.colSpan = 8;
            celda.textContent =
                "No fue posible cargar las solicitudes. Verifica la conexión con el servidor.";

            fila.appendChild(celda);
            requestsBody.appendChild(fila);

            if (tableCount) {
                tableCount.textContent = "Error al cargar la información.";
            }
        }
    }

    // Escuchar cambios en los filtros
    if (searchInput) {
        searchInput.addEventListener("input", filtrarSolicitudes);
    }

    if (statusFilter) {
        statusFilter.addEventListener("change", filtrarSolicitudes);
    }

    if (typeFilter) {
        typeFilter.addEventListener("change", filtrarSolicitudes);
    }

    // Cargar informacion al abrir la pagina
    cargarSolicitudes();
});
