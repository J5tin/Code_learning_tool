import java.util.Comparator;
import java.util.List;

class Library {
  /** The number of pages in all the books. */
  public static int totalPages(List<Book> books) {
    return books.stream().map(book -> book.pages()).reduce(0, (a, b) -> a + b);
  }

  /** Titles of books with at least this many pages, in alphabetical order. */
  public static List<String> longBooks(List<Book> books, int pages) {
    return books.stream()
        .filter(book -> book.pages() >= pages)
        .map(book -> book.title())
        .distinct()
        .sorted()
        .toList();
  }

  /** How many different tags there are. */
  public static int countTags(List<Book> books) {
    return (int) books.stream().flatMap(book -> book.tags().stream()).distinct().count();
  }

  /** The first of the longest titles, or "" if there are no books. */
  public static String longestTitle(List<Book> books) {
    return books.stream()
        .map(book -> book.title())
        .sorted(Comparator.comparing(title -> -title.length()))
        .findFirst()
        .orElse("");
  }

  /** One list of titles per tag, with the tags in the order they first appear. */
  public static List<List<String>> booksByTag(List<Book> books) {
    return books.stream()
        .flatMap(book -> book.tags().stream())
        .distinct()
        .map(tag -> books.stream()
            .filter(book -> book.tags().contains(tag))
            .map(book -> book.title())
            .toList())
        .toList();
  }
}
