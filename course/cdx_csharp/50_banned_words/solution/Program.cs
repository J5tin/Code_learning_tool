using System;
using System.Collections.Generic;

class Program
{
  static void Main()
  {
    string message = "BOO! That was a silly idea.";
    List<string> bannedWords = new List<string> { "boo", "silly", "loser" };

    string lower = message.ToLower();
    foreach (string word in bannedWords)
    {
      Console.WriteLine($"Contains '{word}': {lower.Contains(word)}");
    }
  }
}
