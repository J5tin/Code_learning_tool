import { useState } from "react";

export default function App() {
  const [seconds, setSeconds] = useState(0);

  setTimeout(() => setSeconds(seconds + 1), 1000);

  return (
    <div>
      <h2>Time Starts Now!</h2>
      <p>{seconds} seconds</p>
    </div>
  );
}
