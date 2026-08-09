const buscador = document.querySelector("#buscador");
const conteo = document.querySelector("#conteo");
const filas = document.querySelectorAll("tbody tr");
const sinResultados = document.querySelector("#sin-resultados");

// Filtrado en el cliente: ocultamos las filas que no coinciden con el texto buscado
buscador.addEventListener("input", () => {
    const texto = buscador.value.trim().toLowerCase();
    let visibles = 0;

    filas.forEach((fila) => {
        const coincide = fila.textContent.toLowerCase().includes(texto);
        fila.hidden = coincide === false;
        if (coincide) visibles++;
    });

    conteo.textContent = visibles === 1 ? "1 libro" : `${visibles} libros`;

    if (sinResultados) {
        sinResultados.hidden = visibles > 0;
    }
});
