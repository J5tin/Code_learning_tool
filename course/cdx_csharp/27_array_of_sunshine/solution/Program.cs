using System;
using System.Collections.Generic;

class Program
{
  static void Main()
  {
    string[] movies = { "Up", "Paddington 2", "Ponyo", "Shrek" };
    int[] ratings = { 98, 99, 91, 88 };

    Console.WriteLine(movies[0] + " - " + ratings[0]);
    Console.WriteLine(movies[1] + " - " + ratings[1]);
    Console.WriteLine(movies[2] + " - " + ratings[2]);
    Console.WriteLine(movies[3] + " - " + ratings[3]);
  }
}
