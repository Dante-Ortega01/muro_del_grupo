const lista = document.getElementById("lista");

async function cargarRecados() {
  const respuesta = await fetch("/api/recados");
  const recados = await respuesta.json();
  lista.replaceChildren();
  if (recados.length === 0) {
    const vacio = document.createElement("li");
    vacio.className = "estado-vacio text-center py-5 w-100";
    vacio.textContent = "Todavía no hay recados. ¡Publica el primero!";
    lista.append(vacio);
    return;
  }
  recados.forEach(mostrarRecado);
}

function mostrarRecado(recado) {
  const tarjeta = document.createElement("li");
  tarjeta.className = "card tarjeta-nota p-3";

  const cuerpo = document.createElement("div");
  cuerpo.className = "card-body";

  const autor = document.createElement("b");
  autor.className = "autor-recado d-block text-uppercase small mb-3";
  autor.textContent = `${recado.nombre}:`;

  const texto = document.createElement("span");
  texto.className = "texto-recado fs-5 text-dark d-block mb-3";
  texto.textContent = recado.texto;

  const eliminar = document.createElement("button");
  eliminar.className = "btn btn-sm btn-outline-secondary btn-eliminar";
  eliminar.textContent = "Eliminar";
  eliminar.addEventListener("click", () => eliminarRecado(recado.id));

  cuerpo.append(autor, texto, eliminar);
  tarjeta.append(cuerpo);
  lista.append(tarjeta);
}

async function publicarRecado() {
  const nombre = prompt("Escribe tu nombre")?.trim();
  if (!nombre) return;

  const texto = prompt("Escribe tu recado")?.trim();
  if (!texto) return;

  const respuesta = await fetch("/api/recados", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ nombre, texto })
  });

  if (respuesta.ok) cargarRecados();
  else alert("No se pudo publicar el recado.");
}

async function eliminarRecado(id) {
  const respuesta = await fetch(`/api/recados/${id}`, { method: "DELETE" });
  if (respuesta.ok) cargarRecados();
  else alert("No se pudo eliminar el recado.");
}

cargarRecados().catch(() => alert("No se pudieron cargar los recados."));
