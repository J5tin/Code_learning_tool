import java.util.ArrayList;

interface Parcel {
  int weight();
}

interface Fragile {
  String warning();
}

class Letter implements Parcel {
  @Override
  public int weight() {
    return 1;
  }
}

class Crate implements Parcel {
  private final int weight;

  public Crate(int weight) {
    if (weight < 1) {
      throw new IllegalArgumentException("weight must be at least 1");
    }
    this.weight = weight;
  }

  @Override
  public int weight() {
    return this.weight;
  }
}

class Vase implements Parcel, Fragile {
  @Override
  public int weight() {
    return 5;
  }

  @Override
  public String warning() {
    return "Do not drop";
  }
}

class DepotFullException extends Exception {
}

class Depot {
  private final int maxWeight;
  private final ArrayList<Parcel> parcels = new ArrayList<>();

  public Depot(int maxWeight) {
    this.maxWeight = maxWeight;
  }

  public void store(Parcel p) throws DepotFullException {
    if (this.weight() + p.weight() > this.maxWeight) {
      this.parcels.add(p);
      throw new DepotFullException();
    }
    this.parcels.add(p);
  }

  public int weight() {
    int total = 0;
    for (Parcel p : this.parcels) {
      total += p.weight();
    }
    return total;
  }

  public ArrayList<String> warnings() {
    ArrayList<String> warnings = new ArrayList<>();
    for (Parcel p : this.parcels) {
      if (p instanceof Fragile) {
        warnings.add(((Fragile) p).warning());
      }
    }
    return warnings;
  }
}
