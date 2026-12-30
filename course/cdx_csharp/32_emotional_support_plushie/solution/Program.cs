using System;
using System.Collections.Generic;

class Program
{
  static void Main()
  {
    string[] toys = { "Teddy bear", "Robot", "Toy train", "Dinosaur", "Rubber duck", "Yo-yo" };

    for (int i = 0; i < toys.Length; i++)
    {
      Console.WriteLine((i + 1) + ". " + toys[i]);
    }
  }
}
