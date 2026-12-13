import { useEffect, useState } from 'react'
import Encabezado from './components/Encabezado.jsx'
import FormularioRecado from './components/FormularioRecado.jsx'
import ListaRecados from './components/ListaRecados.jsx'
import { crearRecado, darLike, eliminarRecado, obtenerRecados } from './services/recadosApi.js'
import './App.css'

function App() {
  const [recados, setRecados] = useState([])
  const [cargando, setCargando] = useState(true)
  const [publicando, setPublicando] = useState(false)
  const [formularioAbierto, setFormularioAbierto] = useState(false)
  const [error, setError] = useState('')

  useEffect(() => {
    obtenerRecados()
      .then(setRecados)
      .catch(() => setError('No se pudieron cargar los recados. Comprueba que el servidor esté activo.'))
      .finally(() => setCargando(false))
  }, [])

  async function publicarRecado(datos) {
    setPublicando(true)
    setError('')
    try {
      const nuevoRecado = await crearRecado(datos)
      setRecados((actuales) => [nuevoRecado, ...actuales])
      setFormularioAbierto(false)
      return true
    } catch {
      setError('No se pudo publicar el recado. Inténtalo de nuevo.')
      return false
    } finally {
      setPublicando(false)
    }
  }

  async function borrarRecado(id) {
    setError('')
    try {
      await eliminarRecado(id)
      setRecados((actuales) => actuales.filter((recado) => recado.id !== id))
    } catch {
      setError('No se pudo eliminar el recado. Inténtalo de nuevo.')
    }
  }

  async function gustarRecado(id) {
    setError('')
    try {
      const actualizado = await darLike(id)
      setRecados((actuales) => actuales.map((recado) => recado.id === id ? actualizado : recado))
    } catch {
      setError('No se pudo registrar el "me gusta". Inténtalo de nuevo.')
    }
  }

  return (
    <main className="pagina-muro">
      <div className="contenedor-muro">
        <Encabezado />

        {error && <p className="mensaje-error" role="alert">{error}</p>}

        <ListaRecados
          recados={recados}
          cargando={cargando}
          onEliminar={borrarRecado}
          onLike={gustarRecado}
        />

        <div className="zona-publicacion">
          {!formularioAbierto ? (
            <button className="boton-publicar" onClick={() => setFormularioAbierto(true)}>
              <span aria-hidden="true">＋</span> Publicar un recado
            </button>
          ) : (
            <FormularioRecado
              onPublicar={publicarRecado}
              publicando={publicando}
              onCancelar={() => setFormularioAbierto(false)}
            />
          )}
        </div>
      </div>
    </main>
  )
}

export default App
