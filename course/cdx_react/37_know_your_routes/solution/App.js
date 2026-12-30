import { Routes, Route, Link } from "react-router-dom";

function Home() {
  return <h1>Home</h1>;
}

function Tea() {
  return <h1>Tea</h1>;
}

function Coffee() {
  return <h1>Coffee</h1>;
}

export default function App() {
  return (
    <div>
      <nav>
        <Link to="/">Home</Link> <Link to="/tea">Tea</Link> <Link to="/coffee">Coffee</Link>
      </nav>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/tea" element={<Tea />} />
        <Route path="/coffee" element={<Coffee />} />
      </Routes>
    </div>
  );
}
