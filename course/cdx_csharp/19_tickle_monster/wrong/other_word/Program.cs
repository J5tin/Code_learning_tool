using System;
using System.Collections.Generic;

class Program
{
  static void Main()
  {
    Console.WriteLine("Tickle tickle");
    string input = Console.ReadLine();

    while (input != "hihi")
    {
      Console.WriteLine("Tickle tickle");
      input = Console.ReadLine();
    }
  }
}
