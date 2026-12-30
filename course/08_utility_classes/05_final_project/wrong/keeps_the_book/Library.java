import java.util.ArrayList;
import java.util.HashMap;

public class Library {
  private HashMap<String, Integer> shelf = new HashMap<>();
  private HashMap<String, ArrayList<String>> loans = new HashMap<>();

  public void addBook(String title, int copies) {
    shelf.put(title, available(title) + copies);
  }

  public int available(String title) {
    return shelf.getOrDefault(title, 0);
  }

  public ArrayList<String> booksOf(String person) {
    return loans.getOrDefault(person, new ArrayList<>());
  }

  public boolean borrow(String person, String title) {
    ArrayList<String> books = booksOf(person);
    if (available(title) == 0 || books.size() >= 3) {
      return false;
    }
    addBook(title, -1);
    books.add(title);
    loans.put(person, books);
    return true;
  }

  public boolean giveBack(String person, String title) {
    if (!booksOf(person).contains(title)) {
      return false;
    }
    addBook(title, 1);
    return true;
  }
}
