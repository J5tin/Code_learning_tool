using System;
using System.Collections.Generic;

class Program
{
  static void Main()
  {
    int level = 1;
    string input = "";

    while (input != "come back")
    {
      Console.WriteLine("You fade further. Level " + level);
      level++;
      input = Console.ReadLine();
    }
  }
}
