import { useState } from "react";

export default function App() {
  const [volume, setVolume] = useState(50);

  function handleKeyDown(event) {
    if (event.key === "ArrowUp") {
      setVolume(volume + 5);
    } else if (event.key === "ArrowDown") {
      setVolume(Math.max(volume - 5, 0));
    }
  }

  return (
    <div>
      <p>Volume: {volume}</p>
      <input placeholder="Click here, then use the arrows" onKeyDown={handleKeyDown} />
    </div>
  );
}
