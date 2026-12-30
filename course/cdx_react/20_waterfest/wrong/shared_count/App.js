import { useState } from "react";

export default function App() {
  const [interested, setInterested] = useState(0);
  const [going, setGoing] = useState(0);
  const [showHint, setShowHint] = useState(false);

  return (
    <div>
      <h2>WaterFest</h2>
      <button onClick={() => setInterested(interested + 1)}>Interested ({interested})</button>
      <button
        onClick={() => setInterested(interested + 1)}
        onMouseOver={() => setShowHint(true)}
        onMouseLeave={() => setShowHint(false)}
      >
        Going ({going})
      </button>
      {showHint && <p className="hint">Bring a towel!</p>}
    </div>
  );
}
