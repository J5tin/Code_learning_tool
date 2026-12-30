using System;
using System.Collections.Generic;

class Program
{
  static void Main()
  {
    List<int> sauceRatings = new List<int> { 23000, 10000, 50000, 2000000, 135600, 693000 };

    int highest = sauceRatings[0];
    int lowest = sauceRatings[0];
    foreach (int rating in sauceRatings)
    {
      highest = Math.Max(highest, rating);
      lowest = Math.Min(lowest, rating);
    }
    Console.WriteLine($"Hottest sauce: {highest} SHU");
    Console.WriteLine($"Mildest sauce: {lowest} SHU");
  }
}
