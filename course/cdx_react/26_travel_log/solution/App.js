import { useState } from "react";

export default function App() {
  const [trips, setTrips] = useState([]);
  const [destination, setDestination] = useState("");
  const [group, setGroup] = useState(1);
  const [insurance, setInsurance] = useState(false);

  function handleSubmit(e) {
    e.preventDefault();
    setTrips([...trips, `${destination} for ${group} ${insurance ? "with" : "without"} insurance`]);
    setDestination("");
    setGroup(1);
    setInsurance(false);
  }

  return (
    <div>
      <form onSubmit={handleSubmit}>
        <input name="destination" value={destination} onChange={(e) => setDestination(e.target.value)} />
        <input name="group" type="number" min="1" value={group} onChange={(e) => setGroup(e.target.value)} />
        <label>
          <input type="checkbox" checked={insurance} onChange={(e) => setInsurance(e.target.checked)} />
          Insurance
        </label>
        <button type="submit">Book</button>
      </form>
      <ul>
        {trips.map((trip, i) => <li key={i}>{trip}</li>)}
      </ul>
    </div>
  );
}
