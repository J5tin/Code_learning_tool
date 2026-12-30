using System;

class Program
{
  static void Main()
  {
    Allergies("tomato");
    Allergies("dairy");
    Allergies("nuts");
  }

  static void Allergies(string food)
  {
    Console.WriteLine("We'll provide snacks without " + food + "!");
  }
}
