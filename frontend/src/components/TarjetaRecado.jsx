import PokemonAvatar from './PokemonAvatar.jsx'

function TarjetaRecado({ recado, onEliminar, onLike }) {
  return (
    <li className="tarjeta-recado">
      <div className="contenido-recado">
        <PokemonAvatar pokemon={recado.avatar} autor={recado.autor} />
        <b className="autor-recado">{recado.autor}</b>
        <p>{recado.texto}</p>
        <button
          className="boton-like"
          type="button"
          onClick={() => onLike(recado.id)}
          aria-label={`Me gusta: ${recado.likes}`}
        >
          ♥ {recado.likes}
        </button>
        <button
          className="boton-eliminar"
          type="button"
          onClick={() => onEliminar(recado.id)}
          aria-label={`Eliminar recado de ${recado.autor}`}
        >
          Eliminar
        </button>
      </div>
    </li>
  )
}

export default TarjetaRecado
