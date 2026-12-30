class Speaker {
  private String deviceName;
  private int volume;

  public String getDeviceName() {
    return deviceName;
  }

  public int getVolume() {
    return volume;
  }

  public void setDeviceName(String deviceName) {
    if (deviceName.isEmpty()) {
      this.deviceName = "Speaker";
    } else {
      this.deviceName = deviceName;
    }
  }

  public void setVolume(int volume) {
    if (volume > 10) {
      this.volume = 10;
    } else if (volume < -100) {
      this.volume = 0;
    } else {
      this.volume = volume;
    }
  }
}

public class Main {
  public static void main(String[] args) {
    Speaker speaker = new Speaker();
    speaker.setDeviceName("");
    speaker.setVolume(50);
    System.out.println(speaker.getDeviceName() + " at " + speaker.getVolume());
  }
}
