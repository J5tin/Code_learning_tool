import { useState } from "react";

export default function App() {
  const [name, setName] = useState("");
  const [scores, setScores] = useState([]);

  function handleSubmit(e) {
    e.preventDefault();
    if (name.length > 3) {
      alert("Name must be 3 characters or less.");
    } else {
      setScores([...scores, name]);
      setName("");
    }
  }

  return (
    <div>
      <form onSubmit={handleSubmit}>
        <input value={name} onChange={(e) => setName(e.target.value)} required />
        <button type="submit">Submit</button>
      </form>
      <ul>
        {scores.map((score, i) => <li key={i}>{score}</li>)}
      </ul>
    </div>
  );
}
