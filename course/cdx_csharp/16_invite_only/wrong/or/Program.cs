using System;
using System.Collections.Generic;

class Program
{
  static void Main()
  {
    int age = int.Parse(Console.ReadLine());
    bool hasInvite = Console.ReadLine() == "yes";

    if (age > 21 || hasInvite)
    {
      Console.WriteLine("Come on in!");
    }
    else
    {
      Console.WriteLine("Not tonight, buddy");
    }
  }
}
