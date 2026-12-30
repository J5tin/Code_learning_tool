import { Routes, Route, Link, useParams } from "react-router-dom";

const games = [
  { year: 1986, title: "The Legend of Zelda" },
  { year: 1998, title: "Ocarina of Time" },
  { year: 2017, title: "Breath of the Wild" },
];

function Home() {
  return (
    <ul>
      {games.map((game) => <li key={game.year}><Link to={`/game/${game.year}`}>{game.title}</Link></li>)}
      <li><Link to="/game/1999">Lost game</Link></li>
    </ul>
  );
}

function Game() {
  const { year } = useParams();
  const game = games.find((game) => game.year === Number(year));

  if (!game) {
    return <h1>Unknown game</h1>;
  }
  return (
    <div>
      <h1>{game.title}</h1>
      <p>Released in {game.year}</p>
    </div>
  );
}

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<Home />} />
      <Route path="/game/:year" element={<Game />} />
    </Routes>
  );
}
