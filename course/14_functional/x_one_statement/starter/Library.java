import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

class Library {
  /** The number of pages in all the books. */
  public static int totalPages(List<Book> books) {
    int total = 0;
    for (Book book : books) {
      total += book.pages();
    }
    return total;
  }

  /** Titles of books with at least this many pages, in alphabetical order. */
  public static List<String> longBooks(List<Book> books, int pages) {
    List<String> titles = new ArrayList<>();
    for (Book book : books) {
      if (book.pages() >= pages) {
        titles.add(book.title());
      }
    }
    titles.sort(Comparator.naturalOrder());
    return titles;
  }

  /** How many different tags there are. */
  public static int countTags(List<Book> books) {
    List<String> seen = new ArrayList<>();
    for (Book book : books) {
      for (String tag : book.tags()) {
        if (!seen.contains(tag)) {
          seen.add(tag);
        }
      }
    }
    return seen.size();
  }

  /** The first of the longest titles, or "" if there are no books. */
  public static String longestTitle(List<Book> books) {
    String longest = "";
    for (Book book : books) {
      if (book.title().length() > longest.length()) {
        longest = book.title();
      }
    }
    return longest;
  }

  /** One list of titles per tag, with the tags in the order they first appear. */
  public static List<List<String>> booksByTag(List<Book> books) {
    List<String> tags = new ArrayList<>();
    List<List<String>> groups = new ArrayList<>();
    for (Book book : books) {
      for (String tag : book.tags()) {
        if (!tags.contains(tag)) {
          tags.add(tag);
          groups.add(new ArrayList<>());
        }
        groups.get(tags.indexOf(tag)).add(book.title());
      }
    }
    return groups;
  }
}
