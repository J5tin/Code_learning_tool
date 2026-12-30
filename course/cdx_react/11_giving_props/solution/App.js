const people = [
  { name: "Dan", job: "Developer", website: "https://example.com/dan" },
  { name: "Fatima", job: "Doctor", website: "https://example.com/fatima" },
  { name: "Juan", job: "Teacher", website: "https://example.com/juan" },
];

export default function App() {
  return (
    <div>
      {people.map((person) => (
        <div key={person.name}>
          <h2>{person.name}</h2>
          <h3>Specialty: {person.job}</h3>
          <a href={person.website}>Learn more</a>
        </div>
      ))}
    </div>
  );
}
