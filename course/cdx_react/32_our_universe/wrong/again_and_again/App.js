import { useState, useEffect } from "react";

const address = "https://api.nasa.gov/planetary/apod?api_key=DEMO_KEY";

export default function App() {
  const [picture, setPicture] = useState(null);

  useEffect(() => {
    async function load() {
      const response = await fetch(address);
      setPicture(await response.json());
    }
    load();
  }, [picture?.title]);

  return (
    <div>
      <h1>Picture of the Day</h1>
      {picture && (
        <div>
          <h2>{picture.title}</h2>
          <img src={picture.url} alt={picture.title} />
          <p>{picture.explanation}</p>
        </div>
      )}
    </div>
  );
}
