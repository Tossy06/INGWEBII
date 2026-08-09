const formulario = document.querySelector("#form-libro");
const boton = formulario.querySelector("button");
const mensaje = document.querySelector("#mensaje");

// Enviamos el formulario con fetch para quedarnos en la pagina en vez de
// navegar hacia la respuesta JSON de la API
formulario.addEventListener("submit", async (evento) => {
    evento.preventDefault();
    boton.disabled = true;

    try {
        const respuesta = await fetch("/libros", {
            method: "POST",
            body: new FormData(formulario),
        });
        const datos = await respuesta.json();

        if (respuesta.ok) {
            mostrar(`Libro "${datos.titulo}" creado con id ${datos.id}`, "exito");
            formulario.reset();
        } else {
            mostrar(datos.error || "No se pudo crear el libro", "error");
        }
    } catch {
        mostrar("No se pudo conectar con el servidor", "error");
    } finally {
        boton.disabled = false;
    }
});

function mostrar(texto, tipo) {
    mensaje.textContent = texto;
    mensaje.className = `mensaje ${tipo}`;
    mensaje.hidden = false;
}
