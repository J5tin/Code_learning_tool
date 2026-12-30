using System;
using System.Collections.Generic;

class Program
{
  static void Main()
  {
    string input = "";

    while (input != "uncle")
    {
      input = Console.ReadLine();
      if (input != "uncle")
      {
        Console.WriteLine(input);
      }
    }
  }
}
