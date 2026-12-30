SELECT book_id, title, year
FROM books
LEFT JOIN authors
  ON books.author_id = authors.id;
