import TarjetaRecado from './TarjetaRecado.jsx'

function ListaRecados({ recados, cargando, onEliminar, onLike }) {
  if (cargando) {
    return <p className="estado-lista" role="status">Cargando recados…</p>
  }

  if (recados.length === 0) {
    return <p className="estado-lista" role="status">Todavía no hay recados. ¡Publica el primero!</p>
  }

  return (
    <ul className="lista-recados" aria-label="Recados publicados">
      {recados.map((recado) => (
        <TarjetaRecado
          key={recado.id}
          recado={recado}
          onEliminar={onEliminar}
          onLike={onLike}
        />
      ))}
    </ul>
  )
}

export default ListaRecados
