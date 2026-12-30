import { useState } from "react";

export default function App() {
  const [cookies, setCookies] = useState(0);

  function bake() {
    setCookies((c) => cookies + 1);
  }

  return (
    <div>
      <p>{cookies} Cookies</p>
      <button onClick={bake}>Bake</button>
      <button onClick={() => { bake(); bake(); }}>Double shift</button>
    </div>
  );
}
