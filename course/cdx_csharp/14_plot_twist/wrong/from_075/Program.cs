using System;
using System.Collections.Generic;

class Program
{
  static void Main()
  {
    double compatibility = double.Parse(Console.ReadLine());

    if (compatibility >= 0.75)
    {
      Console.WriteLine("It's a match!");
    }
    else
    {
      Console.WriteLine("Plot twist: you're just friends.");
    }
  }
}
