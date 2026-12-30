using System;

class Program
{
  static void Main()
  {
    int teams = CalculateTeams(24, 4);
    int hours = CalculateHours(6, 12);
    Console.WriteLine(CreateInvite("Boba Night", teams, hours));
  }

  static int CalculateTeams(int attendees, int teamSize)
  {
    return attendees / teamSize;
  }

  static int CalculateHours(int start, int end)
  {
    return start - end;
  }

  static string CreateInvite(string name, int teams, int hours)
  {
    return name + ": " + teams + " teams hack for " + hours + " hours!";
  }
}
