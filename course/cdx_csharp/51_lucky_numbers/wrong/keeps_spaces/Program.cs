using System;
using System.Collections.Generic;

class Program
{
  static void Main()
  {
    string poster = "     WIN UP TO $1,500,000!     ";
    string winners = "Alex, Jordan, Sam";

    string clean = poster.Trim('!').Replace("$1,500,000", "$2,400,000");
    Console.WriteLine(clean);
    foreach (string name in winners.Split(", "))
    {
      Console.WriteLine(name);
    }
  }
}
