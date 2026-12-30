import { useState } from "react";

export default function App() {
  const [name, setName] = useState("");

  return (
    <div>
      <label htmlFor="name">Enter your name: </label>
      <input id="name" value={name} onChange={(e) => setName(e.target.value.toUpperCase())} />
      <p>Top Score: {name}</p>
    </div>
  );
}
