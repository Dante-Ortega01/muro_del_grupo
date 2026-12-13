import { useEffect, useState } from 'react'

function PokemonAvatar({ pokemon, autor }) {
  const [resultado, setResultado] = useState({ pokemon: '', url: '' })
  const nombre = pokemon || 'pikachu'

  useEffect(() => {
    const controlador = new AbortController()
    fetch(`https://pokeapi.co/api/v2/pokemon/${encodeURIComponent(nombre)}`, {
      signal: controlador.signal,
    })
      .then((respuesta) => respuesta.ok ? respuesta.json() : null)
      .then((datos) => {
        setResultado({ pokemon: nombre, url: datos?.sprites?.front_default || '' })
      })
      .catch(() => {})

    return () => controlador.abort()
  }, [nombre])

  return (
    <div className="avatar-pokemon">
      {resultado.pokemon === nombre && resultado.url
        ? <img src={resultado.url} alt={`Pokémon ${nombre}`} />
        : <span aria-label={`Avatar de ${autor}`}>{autor.slice(0, 1).toUpperCase()}</span>}
    </div>
  )
}

export default PokemonAvatar
