import { useState } from "react";

export default function App() {
  const [query, setQuery] = useState("");
  const [books, setBooks] = useState([]);
  const [loading, setLoading] = useState(false);
  const [failed, setFailed] = useState(false);

  async function handleSubmit(e) {
    e.preventDefault();
    setLoading(true);
    setFailed(false);
    try {
      const response = await fetch("https://www.googleapis.com/books/v1/volumes?q=" + encodeURIComponent(query));
      if (!response.ok) throw new Error("The server said no");
      const data = await response.json();
      setBooks(data.items ?? []);
    } catch {
      setFailed(true);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div>
      <form onSubmit={handleSubmit}>
        <input value={query} onChange={(e) => setQuery(e.target.value)} />
        <button type="submit">Search</button>
      </form>
      {loading && <p>Loading...</p>}
      {failed && <p>Something went wrong.</p>}
      <ul>
        {books.map((book) => <li key={book.id}>{book.volumeInfo.title}</li>)}
      </ul>
    </div>
  );
}
