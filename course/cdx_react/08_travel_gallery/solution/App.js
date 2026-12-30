export default function App() {
  const gallery = [
    <li key="barcelona"><img src="https://example.com/barcelona.png" alt="Barcelona" /></li>,
    <li key="tokyo"><img src="https://example.com/tokyo.png" alt="Tokyo" /></li>,
    <li key="oslo"><img src="https://example.com/oslo.png" alt="Oslo" /></li>,
  ];

  return <ul>{gallery}</ul>;
}
