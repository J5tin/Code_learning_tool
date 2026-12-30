import { useState, useEffect } from "react";

export default function App() {
  const [color, setColor] = useState("#ffffff");

  useEffect(() => {
    document.body.style.backgroundColor = color;
  }, []); // [color]

  function zap() {
    setColor("#" + Math.floor(Math.random() * 16777216).toString(16).padStart(6, "0"));
  }

  return (
    <div>
      <button onClick={zap}>ZAP!</button>
      <p>{color}</p>
    </div>
  );
}
