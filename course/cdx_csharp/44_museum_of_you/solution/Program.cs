using System;

class Program
{
  static void Main()
  {
    Show(new Artwork("Starry Night", "Vincent van Gogh", 1889));
    Show(new Artwork("Water Lilies", "Claude Monet", 1906));
    Show(new Artwork("Soup Cans", "Andy Warhol", 1962));
  }

  static void Show(Artwork art)
  {
    Console.WriteLine($"{art.title} by {art.artist} ({art.year})");
  }
}

class Artwork
{
  public string title;
  public string artist;
  public int year;

  public Artwork(string title, string artist, int year)
  {
    this.title = title;
    this.artist = artist;
    this.year = year;
  }
}
