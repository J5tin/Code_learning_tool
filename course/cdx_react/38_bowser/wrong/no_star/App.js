import { Routes, Route, Link, NavLink } from "react-router-dom";

function NavBar() {
  return (
    <nav>
      <NavLink to="/one">One</NavLink> <NavLink to="/two">Two</NavLink> <NavLink to="/three">Three</NavLink>
    </nav>
  );
}

function NotFound() {
  return (
    <div>
      <h1>Page not found</h1>
      <Link to="/">Back</Link>
    </div>
  );
}

export default function App() {
  return (
    <div>
      <NavBar />
      <Routes>
        <Route path="/" element={<h1>Welcome</h1>} />
        <Route path="/one" element={<h1>Version one</h1>} />
        <Route path="/two" element={<h1>Version two</h1>} />
        <Route path="/unknown" element={<NotFound />} />
      </Routes>
    </div>
  );
}
