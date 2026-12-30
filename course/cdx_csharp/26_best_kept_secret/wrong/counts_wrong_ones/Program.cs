using System;
using System.Collections.Generic;

class Program
{
  static void Main()
  {
    string secretPhrase = "please let me in";
    string input = "";
    int attempts = -1;

    while (input != secretPhrase)
    {
      Console.WriteLine("Enter the secret phrase:");
      input = Console.ReadLine();
      attempts++;
    }

    Console.WriteLine("The bookshelf shifts aside.");
    Console.WriteLine("Attempts: " + attempts);
  }
}
