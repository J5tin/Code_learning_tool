using System;

class Program
{
  static void Main()
  {
    Book book = new Book();
    book.title = "Emma";
    book.author = "Jane Austen";
    Console.WriteLine(book.title + " by " + book.author);
  }
}

class Book
{
  public string title;
  public string author;
}
