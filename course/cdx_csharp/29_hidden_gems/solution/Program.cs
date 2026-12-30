using System;
using System.Collections.Generic;

class Program
{
  static void Main()
  {
    string[] recommendations = { "Visit the museum", "Walk in the park", "Try the noodles", "See a concert" };
    recommendations[1] = "Visit the waterfront";

    Console.WriteLine(recommendations[0]);
    Console.WriteLine(recommendations[1]);
    Console.WriteLine(recommendations[2]);
    Console.WriteLine(recommendations[3]);
  }
}
