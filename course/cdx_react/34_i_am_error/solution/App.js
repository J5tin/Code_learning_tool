import { useState, useEffect } from "react";

const address = "https://jsonplaceholder.typicode.com/posts/1";

export default function App() {
  const [error, setError] = useState(null);

  useEffect(() => {
    async function load() {
      try {
        const response = await fetch(address);
        if (!response.ok) {
          throw new Error("Failed to fetch data");
        }
        await response.json();
      } catch (problem) {
        setError(problem.message);
      }
    }
    load();
  }, []);

  return <h2>{error ? error : "Yay, no errors!"}</h2>;
}
