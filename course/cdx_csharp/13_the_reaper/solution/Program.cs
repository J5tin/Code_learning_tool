using System;
using System.Collections.Generic;

class Program
{
  static void Main()
  {
    Console.WriteLine("How spicy is it, from 1 to 10?");
    int spiceLevel = int.Parse(Console.ReadLine());

    if (spiceLevel >= 5)
    {
      Console.WriteLine("Ouch! My mouth is burning!");
    }
  }
}
