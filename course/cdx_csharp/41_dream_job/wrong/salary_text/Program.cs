using System;

class Program
{
  static void Main()
  {
    Job dreamJob = new Job();
    dreamJob.title = "Ice cream tester";
    dreamJob.salary = "100000";
    Console.WriteLine(dreamJob.title);
    Console.WriteLine(dreamJob.salary);
  }
}

class Job
{
  public string title;
  public string salary;
}
