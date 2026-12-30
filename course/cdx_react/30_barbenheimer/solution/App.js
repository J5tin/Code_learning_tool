import { createContext, useContext, useState } from "react";

const ThemeContext = createContext();

function Switcher() {
  const { theme, toggle } = useContext(ThemeContext);
  return <button onClick={toggle}>Switch to {theme === "barbie" ? "oppenheimer" : "barbie"}</button>;
}

function Home() {
  const { theme } = useContext(ThemeContext);
  return <h1>{theme}</h1>;
}

export default function App() {
  const [theme, setTheme] = useState("barbie");

  function toggle() {
    setTheme(theme === "barbie" ? "oppenheimer" : "barbie");
  }

  return (
    <ThemeContext.Provider value={{ theme, toggle }}>
      <Switcher />
      <Home />
    </ThemeContext.Provider>
  );
}
