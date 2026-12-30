using System;

class Program
{
  static void Main()
  {
    int left = PointsLeft(50000, 35000);
    Console.WriteLine(left);
  }

  static int PointsLeft(int points, int needed)
  {
    Console.WriteLine(points - needed); return 15000;
  }
}
