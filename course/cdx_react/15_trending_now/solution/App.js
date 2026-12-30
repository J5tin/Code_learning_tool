const movies = [
  { title: "Spirited Away", year: 2001, image: "https://example.com/spirited.jpg" },
  { title: "Up", year: 2009, image: "https://example.com/up.jpg" },
  { title: "Coco", year: 2017, image: "https://example.com/coco.jpg" },
];

function Movie({ title, year, image }) {
  return (
    <div className="movie">
      <img src={image} alt={title} />
      <h3>{title}</h3>
      <h4>Released in {year}</h4>
    </div>
  );
}

function TrendingList({ movies }) {
  return (
    <div>
      <h2>Trending Now</h2>
      {movies.map((movie) => <Movie key={movie.title} {...movie} />)}
    </div>
  );
}

export default function App() {
  return <TrendingList movies={movies} />;
}
