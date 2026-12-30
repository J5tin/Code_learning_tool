using System;

class Program
{
  static void Main()
  {
    CalculateCost("Mitski", 100, 5, 4);
    CalculateCost("Laufey", 150, 6, 5);
  }

  static void CalculateCost(string artist, int ticketPrice, int tickets, int people)
  {
    int cost = ticketPrice * tickets / people;
    Console.WriteLine(artist + ": $" + cost + " per person");
  }
}
