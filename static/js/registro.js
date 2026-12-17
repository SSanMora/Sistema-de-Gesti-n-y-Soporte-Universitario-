document.addEventListener("DOMContentLoaded", () => {
    const requestForm = document.getElementById("requestForm");
    const formFeedback = document.getElementById("formFeedback");

    if (!requestForm) {
        return;
    }

    requestForm.addEventListener("submit", async (evento) => {
        evento.preventDefault();

        if (!requestForm.checkValidity()) {
            requestForm.reportValidity();
            return;
        }

        const datosSolicitud = {
            solicitante: document.getElementById("solicitante").value.trim(),
            rol: document.getElementById("rol").value,
            tipo: document.getElementById("tipo").value,
            descripcion: document.getElementById("descripcion").value.trim(),
            correo_institucional: document.getElementById("contacto").value.trim()
        };

        try {
            const respuesta = await fetch("/api/solicitudes", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(datosSolicitud)
            });

            const resultado = await respuesta.json();

            if (!respuesta.ok) {
                mostrarMensaje(resultado.mensaje, "error");
                return;
            }

            mostrarMensaje(
                `${resultado.mensaje} Código: ${resultado.solicitud.id_solicitud}`,
                "success"
            );

            requestForm.reset();

        } catch (error) {
            mostrarMensaje(
                "No fue posible conectar con el servidor. Intenta nuevamente.",
                "error"
            );

            console.error("Error al registrar solicitud:", error);
        }
    });

    function mostrarMensaje(mensaje, tipo) {
        if (!formFeedback) {
            return;
        }

        formFeedback.textContent = mensaje;
        formFeedback.className = `form-feedback ${tipo}`;
    }
});
