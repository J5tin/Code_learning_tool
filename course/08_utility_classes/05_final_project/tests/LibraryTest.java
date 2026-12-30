import java.util.*;

class LibraryTest {
  public static void main(String[] args) throws Exception {
    Library library = new Library();
    library.addBook("Dune", 1);
    library.addBook("Emma", 2);
    library.addBook("Emma", 3);
    library.addBook("Ulysses", 1);
    Check.same("copies add up", () -> library.available("Emma"), 5);
    Check.same("an unknown book", () -> library.available("Zzz"), 0);
    Check.same("nobody has borrowed yet", () -> library.booksOf("Mei"), List.of());
    Check.same("Mei borrows Dune", () -> library.borrow("Mei", "Dune"), true);
    Check.same("Ravi cannot: none left", () -> library.borrow("Ravi", "Dune"), false);
    Check.same("Mei borrows Emma", () -> library.borrow("Mei", "Emma"), true);
    Check.same("Mei borrows Emma again", () -> library.borrow("Mei", "Emma"), true);
    Check.same("Mei already has 3", () -> library.borrow("Mei", "Ulysses"), false);
    Check.same("a refused loan takes no copy", () -> library.available("Ulysses"), 1);
    Check.same("Mei's books in order", () -> library.booksOf("Mei"), List.of("Dune", "Emma", "Emma"));
    Check.same("Ravi has no Dune to return", () -> library.giveBack("Ravi", "Dune"), false);
    Check.same("Mei returns Dune", () -> library.giveBack("Mei", "Dune"), true);
    Check.same("Mei no longer has it", () -> library.booksOf("Mei"), List.of("Emma", "Emma"));
    Check.same("Dune is back", () -> library.available("Dune"), 1);
    Check.same("Ravi can borrow it now", () -> library.borrow("Ravi", "Dune"), true);
    Check.done();
  }
}
