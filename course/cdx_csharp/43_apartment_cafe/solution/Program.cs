using System;

class Program
{
  static void Main()
  {
    Drink latte = new Drink("Latte", "hot");
    Drink tea = new Drink("Lemon tea", "iced");
    Console.WriteLine($"{latte.name} ({latte.temperature})");
    Console.WriteLine($"{tea.name} ({tea.temperature})");
  }
}

class Drink
{
  public string name;
  public string temperature;

  public Drink(string name, string temperature)
  {
    this.name = name;
    this.temperature = temperature;
  }
}
