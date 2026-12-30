import java.util.*;

class LibraryTest {
  public static void main(String[] args) throws Exception {
    List<Book> books = List.of(
        new Book("Emma", 474, List.of("classic", "love")),
        new Book("Dune", 688, List.of("space", "classic")),
        new Book("Ubik", 224, List.of("space")),
        new Book("Cosmos", 396, List.of("space", "fact")),
        new Book("Animal", 474, List.of("fact")));
    Check.same("totalPages", () -> Library.totalPages(books), 2256);
    Check.same("totalPages of none", () -> Library.totalPages(List.of()), 0);
    Check.same("longBooks", () -> Library.longBooks(books, 474), List.of("Animal", "Dune", "Emma"));
    Check.same("longBooks, another limit", () -> Library.longBooks(books, 600), List.of("Dune"));
    Check.same("longBooks with equal titles", () -> Library.longBooks(List.of(
        new Book("B", 9, List.of()), new Book("A", 9, List.of()), new Book("B", 9, List.of())), 5),
        List.of("A", "B", "B"));
    Check.same("booksByTag without tags", () -> Library.booksByTag(
        List.of(new Book("B", 9, List.of()))), List.of());
    Check.same("countTags", () -> Library.countTags(books), 4);
    Check.same("longestTitle: the first of two", () -> Library.longestTitle(books), "Cosmos");
    Check.same("longestTitle of none", () -> Library.longestTitle(List.of()), "");
    Check.same("booksByTag", () -> Library.booksByTag(books), List.of(List.of("Emma", "Dune"),
        List.of("Emma"), List.of("Dune", "Ubik", "Cosmos"), List.of("Cosmos", "Animal")));
    Check.same("a tag made while running", () -> Library.booksByTag(List.of(
        new Book("A", 1, List.of(new String("x"))), new Book("B", 1, List.of(new String("x"))))),
        List.of(List.of("A", "B")));
    Check.done();
  }
}
