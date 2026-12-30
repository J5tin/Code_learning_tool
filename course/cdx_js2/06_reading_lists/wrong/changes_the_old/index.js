const addNewBook = (books, ...newBooks) => { books.push(...newBooks); return books; };

const showList = (name, books) => {
  console.log(`${name}:`);
  for (const book of books) {
    console.log(`${book.title} by ${book.author}`);
  }
};

let wantToRead = [{ title: "Dune", author: "Frank Herbert" }];
wantToRead = addNewBook(
  wantToRead,
  { title: "Emma", author: "Jane Austen" },
  { title: "Momo", author: "Michael Ende" },
);
showList("Want to Read", wantToRead);
