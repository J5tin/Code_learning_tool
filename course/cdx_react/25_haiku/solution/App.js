import { useState } from "react";

const haikus = {
  nature: ["A gentle breeze blows", "Leaves are rustling in the wind", "The hills are quiet"],
  love: ["Your name on my phone", "The whole crowded train goes dim", "I miss my station"],
};

export default function App() {
  const [theme, setTheme] = useState("");

  return (
    <div>
      <select value={theme} onChange={(e) => setTheme(e.target.value)}>
        <option value="">--Select a theme--</option>
        <option value="nature">Nature</option>
        <option value="love">Love</option>
      </select>
      {theme && haikus[theme].map((line) => <p key={line}>{line}</p>)}
    </div>
  );
}
