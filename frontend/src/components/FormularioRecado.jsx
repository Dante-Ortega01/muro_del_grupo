import { useState } from 'react'

function FormularioRecado({ onPublicar, publicando, onCancelar }) {
  const [nombre, setNombre] = useState('')
  const [texto, setTexto] = useState('')
  const [avatar, setAvatar] = useState('')

  async function enviarFormulario(evento) {
    evento.preventDefault()
    const publicado = await onPublicar({
      autor: nombre.trim(),
      texto: texto.trim(),
      avatar: avatar.trim().toLowerCase() || 'pikachu',
    })
    if (publicado) {
      setNombre('')
      setTexto('')
      setAvatar('')
    }
  }

  return (
    <form className="formulario-recado" onSubmit={enviarFormulario}>
      <h2>Escribe un recado</h2>
      <label htmlFor="nombre-recado">Tu nombre</label>
      <input
        id="nombre-recado"
        value={nombre}
        onChange={(evento) => setNombre(evento.target.value)}
        maxLength={50}
        autoFocus
        required
      />
      <label htmlFor="avatar-recado">Pokémon para tu avatar (opcional)</label>
      <input
        id="avatar-recado"
        value={avatar}
        onChange={(evento) => setAvatar(evento.target.value)}
        maxLength={30}
        placeholder="pikachu, eevee, snorlax..."
      />
      <label htmlFor="texto-recado">Tu recado</label>
      <textarea
        id="texto-recado"
        value={texto}
        onChange={(evento) => setTexto(evento.target.value)}
        maxLength={280}
        rows={3}
        required
      />
      <div className="acciones-formulario">
        <button className="boton-secundario" type="button" onClick={onCancelar} disabled={publicando}>
          Cancelar
        </button>
        <button className="boton-publicar" type="submit" disabled={publicando || !nombre.trim() || !texto.trim()}>
          {publicando ? 'Publicando…' : 'Publicar recado'}
        </button>
      </div>
    </form>
  )
}

export default FormularioRecado
