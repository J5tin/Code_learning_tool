class Nursery {
  private final Plant[] plants;
  private int count;

  public Nursery(int max) {
    this.plants = new Plant[max];
    this.count = 0;
  }

  public String addFern(String name, int days) {
    return this.add(new Fern(name, days));
  }

  public String addCactus(String name, int days) {
    return this.add(new Cactus(name, days));
  }

  public String addOrchid(String name, int days) {
    return this.add(new Orchid(name, days));
  }

  private String add(Plant plant) {
    this.plants[this.count] = plant;
    this.count += 1;
    return "Added: " + plant;
  }

  public String all() {
    return this.list(false);
  }

  public String wilted() {
    return this.list(true);
  }

  private String list(boolean onlyWilted) {
    String text = "";
    for (int i = 0; i < this.count; i += 1) {
      if (!onlyWilted || this.plants[i].isWilted()) {
        String gap = text.isEmpty() ? "" : "\n";
        text += gap + i + ": " + this.plants[i];
      }
    }
    return text;
  }

  public void dayPasses() {
    for (int i = 0; i < this.count; i += 1) {
      this.plants[i].age();
    }
  }

  public String water(int number) {
    Plant plant = this.plants[number];
    String answer = plant.water() ? "Watered: " : "Refused: ";
    return answer + plant;
  }

  public int bill() {
    int sum = 0;
    for (int i = 0; i < this.count; i += 1) {
      sum += this.plants[i] instanceof Plant ? this.plants[i].bill() : 0;
    }
    return sum;
  }
}
