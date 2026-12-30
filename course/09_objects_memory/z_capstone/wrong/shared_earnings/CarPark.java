import java.util.ArrayList;

class CarPark {
  public static final int RATE = 2;
  private ArrayList<String> plates = new ArrayList<>();
  private int lots;
  private static int earned = 0;

  public CarPark(int lots) {
    this.lots = lots;
  }

  public boolean enter(String plate) {
    if (this.plates.size() == this.lots || this.plates.contains(plate)) {
      return false;
    }
    this.plates.add(plate);
    return true;
  }

  public int leave(String plate, int hours) {
    if (!this.plates.remove(plate)) {
      return -1;
    }
    int fee = hours * CarPark.RATE;
    this.earned += fee;
    return fee;
  }

  public int earnings() {
    return this.earned;
  }
}
