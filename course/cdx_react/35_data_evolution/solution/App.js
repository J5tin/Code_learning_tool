import { useState, useEffect } from "react";

const address = "https://pokeapi.co/api/v2/pokemon?limit=25";

export default function App() {
  const [pokemon, setPokemon] = useState([]);
  const [search, setSearch] = useState("");

  useEffect(() => {
    async function load() {
      const response = await fetch(address);
      const data = await response.json();
      setPokemon(data.results);
    }
    load();
  }, []);

  const shown = pokemon.filter((p) => p.name.startsWith(search.toLowerCase()));

  return (
    <div>
      <input value={search} onChange={(e) => setSearch(e.target.value)} placeholder="Search" />
      <ul>
        {shown.map((p) => <li key={p.name}>{p.name}</li>)}
      </ul>
    </div>
  );
}
