const http = require("http");
const fs = require("fs");
const path = require("path");

const archivoRecados = path.join(__dirname, "recados.txt");

function leerRecados() {
  const contenido = fs.readFileSync(archivoRecados, "utf8").trim();
  if (!contenido) return [];

  try {
    return JSON.parse(contenido);
  } catch {
    return contenido.split(/\r?\n/).map((linea, indice) => {
      const separador = linea.indexOf(":");
      return {
        id: String(indice + 1),
        nombre: linea.slice(0, separador).trim(),
        texto: linea.slice(separador + 1).trim()
      };
    }).filter(recado => recado.nombre && recado.texto);
  }
}

function guardarRecados(recados) {
  fs.writeFileSync(archivoRecados, JSON.stringify(recados, null, 2), "utf8");
}

function responder(res, estado, datos) {
  res.writeHead(estado, { "Content-Type": "application/json; charset=utf-8" });
  res.end(JSON.stringify(datos));
}

const server = http.createServer((req, res) => {
  const url = new URL(req.url, "http://localhost:3000");

  if (url.pathname === "/api/recados" && req.method === "GET") {
    return responder(res, 200, leerRecados());
  }

  if (url.pathname === "/api/recados" && req.method === "POST") {
    let cuerpo = "";
    req.on("data", parte => cuerpo += parte);
    req.on("end", () => {
      try {
        const { nombre, texto } = JSON.parse(cuerpo);
        if (typeof nombre !== "string" || typeof texto !== "string" || !nombre.trim() || !texto.trim()) {
          return responder(res, 400, { error: "Nombre y recado son obligatorios." });
        }

        const recados = leerRecados();
        const recado = { id: `${Date.now()}-${Math.random()}`, nombre: nombre.trim(), texto: texto.trim() };
        recados.push(recado);
        guardarRecados(recados);
        responder(res, 201, recado);
      } catch {
        responder(res, 400, { error: "Solicitud no válida." });
      }
    });
    return;
  }

  const coincidencia = url.pathname.match(/^\/api\/recados\/([^/]+)$/);
  if (coincidencia && req.method === "DELETE") {
    const recados = leerRecados();
    const restantes = recados.filter(recado => recado.id !== coincidencia[1]);
    if (restantes.length === recados.length) return responder(res, 404, { error: "Recado no encontrado." });
    guardarRecados(restantes);
    return responder(res, 200, { ok: true });
  }

  const ruta = url.pathname === "/" ? "muro.html" : decodeURIComponent(url.pathname.slice(1));
  const archivo = path.resolve(__dirname, ruta);
  if (!archivo.startsWith(`${__dirname}${path.sep}`)) {
    res.writeHead(403);
    return res.end("Prohibido");
  }

  fs.readFile(archivo, (error, contenido) => {
    if (error) {
      res.writeHead(404, { "Content-Type": "text/plain; charset=utf-8" });
      return res.end("No encontrado");
    }

    const tipos = { ".html": "text/html", ".css": "text/css", ".js": "application/javascript" };
    res.writeHead(200, { "Content-Type": `${tipos[path.extname(archivo)] || "application/octet-stream"}; charset=utf-8` });
    res.end(contenido);
  });
});

server.listen(3000, () => console.log("Servidor listo en http://localhost:3000"));
