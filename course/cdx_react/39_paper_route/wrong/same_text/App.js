import { Routes, Route, Link } from "react-router-dom";

const places = [
  { path: "/", name: "House", text: "The door is open." },
  { path: "/garden", name: "Garden", text: "The tomatoes are ripe." },
  { path: "/school", name: "School", text: "It is Sunday, so it is empty." },
  { path: "/museum", name: "Museum", text: "Please do not touch the bones." },
];

function Place({ name, text }) {
  return (
    <div>
      <h2>{name}</h2>
      <p>{text}</p>
    </div>
  );
}

export default function App() {
  return (
    <div>
      <nav>
        {places.map((place) => <Link key={place.path} to={place.path}>{place.name}</Link>)}
      </nav>
      <Routes>
        {places.map((place) => (
          <Route key={place.path} path={place.path} element={<Place name={place.name} text={places[0].text} />} />
        ))}
      </Routes>
    </div>
  );
}
