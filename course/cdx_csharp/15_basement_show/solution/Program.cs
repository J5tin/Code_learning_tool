using System;
using System.Collections.Generic;

class Program
{
  static void Main()
  {
    int noiseLevel = int.Parse(Console.ReadLine());

    if (noiseLevel < 40)
    {
      Console.WriteLine("No complaints yet");
    }
    else if (noiseLevel <= 70)
    {
      Console.WriteLine("The neighbors are getting annoyed");
    }
    else
    {
      Console.WriteLine("We're gonna get shut down!");
    }
  }
}
