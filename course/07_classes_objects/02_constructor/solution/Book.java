public class Book {
  String title;
  int pages;
  int pagesRead;

  public Book(String title, int pages) {
    this.title = title;
    this.pages = pages;
  }

  void read(int pages) {
    pagesRead += pages;
    if (pagesRead > this.pages) {
      pagesRead = this.pages;
    }
  }

  boolean isFinished() {
    return pagesRead == pages;
  }
}
