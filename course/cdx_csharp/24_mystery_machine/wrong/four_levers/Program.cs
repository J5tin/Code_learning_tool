using System;
using System.Collections.Generic;

class Program
{
  static void Main()
  {
    int timeDistortion = 0;

    for (int i = 0; i < 4; i++)
    {
      timeDistortion += 3;
    }
    Console.WriteLine("Time distortion: " + timeDistortion);
  }
}
