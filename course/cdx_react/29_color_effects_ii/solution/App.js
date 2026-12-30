import { useState, useEffect } from "react";

export default function App() {
  const [running, setRunning] = useState(false);
  const [count, setCount] = useState(0);

  useEffect(() => {
    if (!running) return;
    const id = setInterval(() => setCount((c) => c + 1), 2000);
    return () => clearInterval(id);
  }, [running]);

  return (
    <div>
      <button onClick={() => setRunning(!running)}>{running ? "Stop" : "Start"}</button>
      <p>{count}</p>
    </div>
  );
}
