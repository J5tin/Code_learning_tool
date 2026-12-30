using System;
using System.Collections.Generic;

class Program
{
  static void Main()
  {
    int totalPeople = 23;
    int ticketsPerBundle = 5;
    int fullBundles = totalPeople % ticketsPerBundle;
    int peopleLeft = totalPeople / ticketsPerBundle;

    Console.WriteLine("Full bundles: " + fullBundles);
    Console.WriteLine("People without tickets: " + peopleLeft);
  }
}
