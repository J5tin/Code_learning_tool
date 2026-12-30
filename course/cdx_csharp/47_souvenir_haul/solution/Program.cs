using System;
using System.Collections.Generic;

class Program
{
  static void Main()
  {
    List<string> souvenirs = new List<string> { "Magnet", "Snow globe", "Plushie", "Sweatshirt", "Postcard" };

    Console.WriteLine(souvenirs.Count);
    souvenirs.Remove("Plushie");
    souvenirs.Remove("Sweatshirt");
    Console.WriteLine(souvenirs.Count);
  }
}
