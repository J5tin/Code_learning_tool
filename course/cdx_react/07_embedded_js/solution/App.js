export default function App() {
  const name = "Mei";
  const birthYear = 2005;

  return (
    <div>
      <p>My name is {name}!</p>
      <p>I turn {new Date().getFullYear() - birthYear} this year.</p>
    </div>
  );
}
