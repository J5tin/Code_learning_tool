using System;

class Program
{
  static void Main()
  {
    Plant plant1 = new Plant { name = "Garlic", height = 30, edible = true };
    Plant plant2 = new Plant { name = "Tomato", height = 110, edible = true };
    Plant plant3 = new Plant { name = "Okra", height = 90, edible = true };
    Plant plant4 = new Plant { name = "Oleander", height = 200, edible = false };

    foreach (Plant plant in new[] { plant1, plant2, plant3, plant4 })
    {
      Console.WriteLine($"{plant.name} is {plant.height} cm tall. Edible: {plant.edible}");
    }
  }
}

class Plant
{
  public string name;
  public int height;
  public bool edible;
}
