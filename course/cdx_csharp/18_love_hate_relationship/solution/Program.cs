using System;
using System.Collections.Generic;

class Program
{
  static void Main()
  {
    Console.WriteLine("Sweet or savory?");
    string answer = Console.ReadLine();

    if (answer == "sweet")
    {
      Console.WriteLine("THINGS YOU LOVE:");
      Console.WriteLine("mango sticky rice");
      Console.WriteLine("long naps");
    }
    else if (answer == "savory")
    {
      Console.WriteLine("THINGS YOU LOVE:");
      Console.WriteLine("chicken rice");
      Console.WriteLine("quiet mornings");
    }
    else
    {
      Console.WriteLine("THINGS YOU HATE:");
      Console.WriteLine("choosing");
      Console.WriteLine("small talk");
    }
  }
}
