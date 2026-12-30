SELECT book_id, title, year
FROM books
INNER JOIN authors
  ON books.author_id = authors.id;
