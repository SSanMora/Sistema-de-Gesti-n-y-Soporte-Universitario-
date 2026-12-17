document.addEventListener("DOMContentLoaded", () => {
    const pendingCount = document.getElementById("pendingCount");
    const progressCount = document.getElementById("progressCount");
    const resolvedCount = document.getElementById("resolvedCount");

    const nextPosition = document.getElementById("nextPosition");
    const nextRequestContent = document.getElementById("nextRequestContent");

    const queueCount = document.getElementById("queueCount");
    const queueList = document.getElementById("queueList");

    const currentAttentionList = document.getElementById("currentAttentionList");
    const attentionFeedback = document.getElementById("attentionFeedback");

    // Clases CSS para los estados
    const clasesEstado = {
        "Pendiente": "pending",
        "En atención": "progress",
        "Resuelta": "resolved",
        "Cancelada": "cancelled"
    };

    // Consultar información inicial
    cargarInformacion();

    // Cargar toda la información de atención
    async function cargarInformacion() {
        await Promise.all([
            cargarEstadisticas(),
            cargarCola(),
            cargarSolicitudesEnAtencion()
        ]);
    }

    // Consultar estadísticas
    async function cargarEstadisticas() {
        try {
            const respuesta = await fetch("/api/estadisticas");

            if (!respuesta.ok) {
                throw new Error("No fue posible consultar las estadísticas.");
            }

            const datos = await respuesta.json();

            if (pendingCount) {
                pendingCount.textContent = datos["Pendiente"];
            }

            if (progressCount) {
                progressCount.textContent = datos["En atención"];
            }

            if (resolvedCount) {
                resolvedCount.textContent = datos["Resuelta"];
            }

        } catch (error) {
            console.error("Error al cargar estadísticas:", error);
        }
    }

    // Consultar la cola de solicitudes pendientes
    async function cargarCola() {
        try {
            const respuesta = await fetch("/api/solicitudes/estado/Pendiente");

            if (!respuesta.ok) {
                throw new Error("No fue posible consultar la cola.");
            }

            const solicitudes = await respuesta.json();

            mostrarCola(solicitudes);

            // Consultar el siguiente elemento de la cola FIFO
            await cargarSiguiente();

        } catch (error) {
            console.error("Error al cargar la cola:", error);

            if (queueList) {
                queueList.textContent =
                    "No fue posible cargar las solicitudes pendientes.";
            }
        }
    }

    // Mostrar las solicitudes pendientes
    function mostrarCola(solicitudes) {
        if (!queueList) {
            return;
        }

        queueList.replaceChildren();

        if (queueCount) {
            queueCount.textContent =
                `${solicitudes.length} ${solicitudes.length === 1 ? "solicitud" : "solicitudes"}`;
        }

        if (solicitudes.length === 0) {
            const mensaje = document.createElement("p");
            mensaje.className = "muted";
            mensaje.textContent = "No hay solicitudes pendientes en la cola.";

            queueList.appendChild(mensaje);
            return;
        }

        solicitudes.forEach((solicitud, indice) => {
            const elemento = document.createElement("article");
            elemento.className = "queue-item";

            const numero = document.createElement("div");
            numero.className = "queue-number";
            numero.textContent = String(indice + 1).padStart(2, "0");

            const informacion = document.createElement("div");
            informacion.className = "queue-item-info";

            const nombre = document.createElement("strong");
            nombre.textContent = solicitud.solicitante;

            const detalle = document.createElement("small");
            detalle.textContent =
                `#${solicitud.id_solicitud} · ${solicitud.rol_solicitante}`;

            informacion.appendChild(nombre);
            informacion.appendChild(detalle);

            const categoria = document.createElement("span");
            categoria.className = "category-tag";
            categoria.textContent = solicitud.tipo;

            const estado = document.createElement("span");
            estado.className = "status pending";
            estado.textContent = solicitud.estado;

            elemento.appendChild(numero);
            elemento.appendChild(informacion);
            elemento.appendChild(categoria);
            elemento.appendChild(estado);

            queueList.appendChild(elemento);
        });
    }

    // Consultar la primera solicitud pendiente
    async function cargarSiguiente() {
        try {
            const respuesta = await fetch("/api/atencion/siguiente");

            if (!respuesta.ok) {
                throw new Error("No fue posible consultar la siguiente solicitud.");
            }

            const resultado = await respuesta.json();

            mostrarSiguiente(resultado.solicitud);

        } catch (error) {
            console.error("Error al consultar siguiente solicitud:", error);

            if (nextRequestContent) {
                nextRequestContent.textContent =
                    "No fue posible consultar la siguiente solicitud.";
            }
        }
    }

    // Mostrar la solicitud que está al frente de la cola
    function mostrarSiguiente(solicitud) {
        if (!nextRequestContent) {
            return;
        }

        nextRequestContent.replaceChildren();

        if (!solicitud) {
            if (nextPosition) {
                nextPosition.textContent = "Sin solicitudes";
            }

            const informacion = document.createElement("div");
            informacion.className = "next-request-info";

            const titulo = document.createElement("h3");
            titulo.textContent = "No hay solicitudes pendientes";

            const descripcion = document.createElement("p");
            descripcion.className = "request-description";
            descripcion.textContent =
                "Cuando se registre una nueva solicitud, aparecerá aquí.";

            informacion.appendChild(titulo);
            informacion.appendChild(descripcion);

            nextRequestContent.appendChild(informacion);
            return;
        }

        if (nextPosition) {
            nextPosition.textContent = "Posición 01";
        }

        const avatar = document.createElement("div");
        avatar.className = "request-avatar";
        avatar.textContent = obtenerIniciales(solicitud.solicitante);

        const informacion = document.createElement("div");
        informacion.className = "next-request-info";

        const identificador = document.createElement("span");
        identificador.className = "id-cell";
        identificador.textContent = `#${solicitud.id_solicitud}`;

        const nombre = document.createElement("h3");
        nombre.textContent = solicitud.solicitante;

        const detalle = document.createElement("p");
        detalle.textContent =
            `${solicitud.rol_solicitante} · ${solicitud.tipo}`;

        const descripcion = document.createElement("p");
        descripcion.className = "request-description";
        descripcion.textContent = solicitud.descripcion;

        const estado = document.createElement("span");
        estado.className = "status pending";
        estado.textContent = solicitud.estado;

        informacion.appendChild(identificador);
        informacion.appendChild(nombre);
        informacion.appendChild(detalle);
        informacion.appendChild(descripcion);
        informacion.appendChild(estado);

        const accion = document.createElement("div");
        accion.className = "next-request-action";

        const boton = document.createElement("button");
        boton.className = "btn btn-primary";
        boton.type = "button";
        boton.textContent = "Iniciar atención →";

        boton.addEventListener("click", iniciarAtencion);

        const ayuda = document.createElement("small");
        ayuda.textContent =
            "Esta solicitud será la primera en atenderse.";

        accion.appendChild(boton);
        accion.appendChild(ayuda);

        nextRequestContent.appendChild(avatar);
        nextRequestContent.appendChild(informacion);
        nextRequestContent.appendChild(accion);
    }

    // Iniciar atención de la primera solicitud de la cola
    async function iniciarAtencion() {
        try {
            const respuesta = await fetch("/api/atencion/siguiente", {
                method: "POST"
            });

            const resultado = await respuesta.json();

            if (!respuesta.ok) {
                mostrarMensaje(resultado.mensaje, "error");
                return;
            }

            mostrarMensaje(resultado.mensaje, "success");

            await cargarInformacion();

        } catch (error) {
            console.error("Error al iniciar atención:", error);

            mostrarMensaje(
                "No fue posible conectar con el servidor.",
                "error"
            );
        }
    }

    // Consultar solicitudes que están en atención
    async function cargarSolicitudesEnAtencion() {
        try {
            const respuesta = await fetch(
                "/api/solicitudes/estado/En%20atención"
            );

            if (!respuesta.ok) {
                throw new Error("No fue posible consultar las solicitudes en atención.");
            }

            const solicitudes = await respuesta.json();

            mostrarSolicitudesEnAtencion(solicitudes);

        } catch (error) {
            console.error("Error al cargar solicitudes en atención:", error);

            if (currentAttentionList) {
                currentAttentionList.textContent =
                    "No fue posible cargar las solicitudes en atención.";
            }
        }
    }

    // Mostrar solicitudes que están siendo atendidas
    function mostrarSolicitudesEnAtencion(solicitudes) {
        if (!currentAttentionList) {
            return;
        }

        currentAttentionList.replaceChildren();

        if (solicitudes.length === 0) {
            const mensaje = document.createElement("p");
            mensaje.className = "muted";
            mensaje.textContent = "No hay solicitudes en atención actualmente.";

            currentAttentionList.appendChild(mensaje);
            return;
        }

        solicitudes.forEach((solicitud) => {
            const elemento = document.createElement("article");
            elemento.className = "queue-item";

            const avatar = document.createElement("div");
            avatar.className = "request-avatar small-avatar";
            avatar.textContent = obtenerIniciales(solicitud.solicitante);

            const informacion = document.createElement("div");
            informacion.className = "queue-item-info";

            const nombre = document.createElement("strong");
            nombre.textContent = solicitud.solicitante;

            const detalle = document.createElement("small");
            detalle.textContent =
                `#${solicitud.id_solicitud} · ${solicitud.rol_solicitante} · ${solicitud.tipo}`;

            informacion.appendChild(nombre);
            informacion.appendChild(detalle);

            const estado = document.createElement("span");
            estado.className =
                `status ${clasesEstado[solicitud.estado] || ""}`;
            estado.textContent = solicitud.estado;

            const boton = document.createElement("button");
            boton.className = "btn btn-light btn-small";
            boton.type = "button";
            boton.textContent = "Marcar resuelta";

            boton.addEventListener("click", () => {
                resolverSolicitud(solicitud.id_solicitud);
            });

            elemento.appendChild(avatar);
            elemento.appendChild(informacion);
            elemento.appendChild(estado);
            elemento.appendChild(boton);

            currentAttentionList.appendChild(elemento);
        });
    }

    // Resolver una solicitud
    async function resolverSolicitud(idSolicitud) {
        try {
            const respuesta = await fetch(
                `/api/solicitudes/${encodeURIComponent(idSolicitud)}/resolver`,
                {
                    method: "POST"
                }
            );

            const resultado = await respuesta.json();

            if (!respuesta.ok) {
                mostrarMensaje(resultado.mensaje, "error");
                return;
            }

            mostrarMensaje(resultado.mensaje, "success");

            await cargarInformacion();

        } catch (error) {
            console.error("Error al resolver solicitud:", error);

            mostrarMensaje(
                "No fue posible conectar con el servidor.",
                "error"
            );
        }
    }

    // Obtener iniciales del solicitante
    function obtenerIniciales(nombre) {
        if (!nombre) {
            return "NA";
        }

        return nombre
            .trim()
            .split(/\s+/)
            .slice(0, 2)
            .map((palabra) => palabra.charAt(0).toUpperCase())
            .join("");
    }

    // Mostrar mensajes de operación
    function mostrarMensaje(mensaje, tipo) {
        if (!attentionFeedback) {
            return;
        }

        attentionFeedback.textContent = mensaje;
        attentionFeedback.className = `form-feedback ${tipo}`;
    }
});
