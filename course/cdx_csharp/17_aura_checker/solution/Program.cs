using System;
using System.Collections.Generic;

class Program
{
  static void Main()
  {
    Console.WriteLine("Enter a number from 1 to 10:");
    int number = int.Parse(Console.ReadLine());

    if (number >= 8)
    {
      Console.WriteLine("Immaculate vibes");
    }
    else
    {
      Console.WriteLine("I'm detecting some dark energy");
    }
  }
}
