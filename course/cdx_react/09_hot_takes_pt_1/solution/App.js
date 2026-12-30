function Header() {
  return (
    <header>
      <h1>Hot Takes</h1>
      <nav>
        <ul>
          <li>New</li>
          <li>Popular</li>
          <li>Archive</li>
        </ul>
      </nav>
    </header>
  );
}

function Footer() {
  return (
    <footer>
      <ul>
        <li>Contact</li>
        <li>Newsletter</li>
      </ul>
    </footer>
  );
}

export default function App() {
  return (
    <div>
      <Header />
      <Footer />
    </div>
  );
}
