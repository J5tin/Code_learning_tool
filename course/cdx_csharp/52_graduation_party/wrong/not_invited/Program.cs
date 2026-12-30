using System;

class Program
{
  static void Main()
  {
    Border();
    Space(2);
    Console.WriteLine("|         PLEASE COME OVER        |");
    Console.WriteLine("|     to my graduation party     |");
    Space(2);
    Console.WriteLine("|   Saturday, 7 PM, the library  |");
    Space(1);
    Border();
    Console.WriteLine("Bring snacks. 0 or 1 == 1.");
  }

  static void Border()
  {
    Console.WriteLine("o" + new string('*', 32) + "o");
  }

  static void Space(int lines)
  {
    for (int i = 0; i < lines; i++)
    {
      Console.WriteLine("|" + new string(' ', 32) + "|");
    }
  }
}
