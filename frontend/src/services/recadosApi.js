const API_RECADOS = '/api/recados/'

async function solicitar(url, opciones) {
  const respuesta = await fetch(url, opciones)
  if (!respuesta.ok) throw new Error('Error al comunicarse con el servidor.')
  return respuesta.status === 204 ? null : respuesta.json()
}

export function obtenerRecados() {
  return solicitar(API_RECADOS)
}

export function crearRecado(recado) {
  return solicitar(API_RECADOS, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(recado),
  })
}

export function eliminarRecado(id) {
  return solicitar(`${API_RECADOS}${encodeURIComponent(id)}/`, { method: 'DELETE' })
}

export function darLike(id) {
  return solicitar(`${API_RECADOS}${encodeURIComponent(id)}/like/`, { method: 'POST' })
}
