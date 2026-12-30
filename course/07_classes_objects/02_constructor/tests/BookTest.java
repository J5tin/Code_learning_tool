import java.util.*;

class BookTest {
  public static void main(String[] args) throws Exception {
    Book book = new Book("Java Tales", 100);
    Check.same("title is stored", () -> book.title, "Java Tales");
    Check.same("pages is stored", () -> book.pages, 100);
    Check.same("a new book is not finished", () -> book.isFinished(), false);
    book.read(60);
    Check.same("after read(60)", () -> book.pagesRead, 60);
    book.read(70);
    Check.same("never beyond the last page", () -> book.pagesRead, 100);
    Check.same("now it is finished", () -> book.isFinished(), true);
    Check.done();
  }
}
