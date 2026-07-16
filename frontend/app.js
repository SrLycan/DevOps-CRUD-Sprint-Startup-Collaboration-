// Consumimos siempre la ruta LOCAL relativa /api/visitantes.
// Nginx se encarga de enrutarla internamente al backend (sin quemar IPs fijas).
const API_URL = "/api/visitantes";

const form = document.getElementById("formVisitante");
const tabla = document.getElementById("tablaVisitantes");
const msg = document.getElementById("msg");

async function cargarVisitantes() {
  try {
    const res = await fetch(API_URL);
    if (!res.ok) throw new Error("Error al obtener los datos");
    const datos = await res.json();
    tabla.innerHTML = "";
    datos.forEach((v) => {
      const fila = document.createElement("tr");
      fila.innerHTML = `
        <td>${v.id}</td>
        <td>${v.nombre}</td>
        <td>${v.correo}</td>
        <td>${v.categoria_entrada}</td>
      `;
      tabla.appendChild(fila);
    });
  } catch (err) {
    msg.textContent = "No se pudo cargar la lista de visitantes.";
    console.error(err);
  }
}

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const payload = {
    nombre: document.getElementById("nombre").value,
    correo: document.getElementById("correo").value,
    categoria_entrada: document.getElementById("categoria").value,
  };

  try {
    const res = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    if (!res.ok) throw new Error("Error al registrar");
    msg.textContent = "Visitante registrado con éxito.";
    form.reset();
    cargarVisitantes();
  } catch (err) {
    msg.textContent = "Ocurrió un error al registrar.";
    console.error(err);
  }
});

cargarVisitantes();
