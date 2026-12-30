using System;
using System.Collections.Generic;

class Program
{
  static void Main()
  {
    Random random = new Random();
    int red = random.Next(0, 255);
    int green = random.Next(0, 256);
    int blue = random.Next(0, 256);

    Console.WriteLine("RGB: " + red + ", " + green + ", " + blue);
  }
}
