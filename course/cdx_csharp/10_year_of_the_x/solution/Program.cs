using System;
using System.Collections.Generic;

class Program
{
  static void Main()
  {
    Console.WriteLine("What year were you born?");
    int birthYear = int.Parse(Console.ReadLine());
    int wait = (12 - (2026 - birthYear) % 12) % 12;

    Console.WriteLine("Your zodiac year comes again in " + wait + " year(s)!");
  }
}
