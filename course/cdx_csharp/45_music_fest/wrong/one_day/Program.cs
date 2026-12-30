using System;

class Program
{
  static void Main()
  {
    Artist[] artists =
    {
      new Artist("Doechii", "Hip-Hop", "5:00 PM", 1),
      new Artist("MUNA", "Indie", "6:30 PM", 1),
      new Artist("Mitski", "Indie", "8:00 PM", 1),
      new Artist("Beethoven", "Classical", "5:00 PM", 2),
      new Artist("Nina Simone", "Jazz", "6:30 PM", 2),
      new Artist("David Bowie", "Rock", "8:00 PM", 2),
    };

    for (int day = 1; day <= 1; day++)
    {
      Console.WriteLine("DAY " + day);
      foreach (Artist artist in artists)
      {
        if (artist.day == day)
        {
          Console.WriteLine($"{artist.setTime} - {artist.name} ({artist.genre})");
        }
      }
    }
  }
}

class Artist
{
  public string name;
  public string genre;
  public string setTime;
  public int day;

  public Artist(string name, string genre, string setTime, int day)
  {
    this.name = name;
    this.genre = genre;
    this.setTime = setTime;
    this.day = day;
  }
}
