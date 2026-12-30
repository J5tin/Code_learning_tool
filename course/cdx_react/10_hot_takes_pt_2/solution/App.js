function Header() {
  return <header><h1>Hot Takes</h1></header>;
}

function Footer() {
  return <footer>Contact</footer>;
}

function Reviews() {
  return (
    <div id="reviews">
      <article className="review">
        <h2>Cold pizza is better</h2>
        <h3>By Mei</h3>
        <p>It is a breakfast.</p>
      </article>
      <article className="review">
        <h2>Books beat films</h2>
        <h3>By Arjun</h3>
        <p>Nobody tells you what the dragon looks like.</p>
      </article>
      <article className="review">
        <h2>Rain is good weather</h2>
        <h3>By Lena</h3>
        <p>You can stay in.</p>
      </article>
    </div>
  );
}

export default function App() {
  return (
    <div>
      <Header />
      <Reviews />
      <Footer />
    </div>
  );
}
