class SmartLock {
  private String doorName;
  private boolean isLocked;

  public String getDoorName() {
    return doorName;
  }

  public void setDoorName(String doorName) {
    this.doorName = doorName;
  }

  public boolean getIsLocked() {
    return isLocked;
  }

  public void setIsLocked(boolean isLocked) {
    this.isLocked = isLocked;
  }
}

public class Main {
  public static void main(String[] args) {
    SmartLock lock = new SmartLock();
    lock.setDoorName("Front Door");
    lock.setIsLocked(true);
    System.out.println(lock.getDoorName() + " locked: " + lock.getIsLocked());
  }
}
