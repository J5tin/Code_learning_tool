using System;
using System.Collections.Generic;

class Program
{
  static void Main()
  {
    Console.WriteLine("How many tickets do you have?");
    int tickets = int.Parse(Console.ReadLine());
    int costPerPlushie = 50;

    Console.WriteLine("Plushies: " + tickets / costPerPlushie);
    Console.WriteLine("Tickets left over: " + tickets % costPerPlushie);
  }
}
