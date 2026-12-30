import { useState } from "react";
import { Routes, Route, Link } from "react-router-dom";

const pictures = ["Player in blue", "Player in red", "Player on a beach"];

function Home() {
  const [playing, setPlaying] = useState(false);
  return (
    <div>
      <h1>PonoPlayer</h1>
      <button onClick={() => setPlaying(!playing)}>{playing ? "Pause" : "Play"}</button>
    </div>
  );
}

function Gallery() {
  return (
    <div>
      {pictures.map((name, i) => <img key={name} src={`https://example.com/${i}.jpg`} alt={name} />)}
    </div>
  );
}

function Contact() {
  const [name, setName] = useState("");
  const [sent, setSent] = useState("");

  function handleSubmit(e) {
    e.preventDefault();
    setSent(name);
  }

  return (
    <div>
      <form onSubmit={handleSubmit}>
        <input value={name} onChange={(e) => setName(e.target.value)} placeholder="Your name" />
        <button type="submit">Send</button>
      </form>
      {sent && <p>Thanks, {sent}!</p>}
    </div>
  );
}

export default function App() {
  return (
    <div>
      <nav>
        <Link to="/">Home</Link> <Link to="/gallery">Gallery</Link> <Link to="/contact">Contact</Link>
      </nav>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/gallery" element={<Gallery />} />
        <Route path="/contact" element={<Contact />} />
      </Routes>
    </div>
  );
}
