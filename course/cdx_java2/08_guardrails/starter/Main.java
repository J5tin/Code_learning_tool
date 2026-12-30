class Speaker {
  private String deviceName;
  private int volume;

  public String getDeviceName() {
    return deviceName;
  }

  public int getVolume() {
    return volume;
  }

  // Write your setters here
}

public class Main {
  public static void main(String[] args) {
    Speaker speaker = new Speaker();
    speaker.setDeviceName("");
    speaker.setVolume(50);
    System.out.println(speaker.getDeviceName() + " at " + speaker.getVolume());
  }
}
