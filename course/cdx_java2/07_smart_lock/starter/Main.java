class SmartLock {
  private String doorName;
  private boolean isLocked;

  // Write your methods here
}

public class Main {
  public static void main(String[] args) {
    SmartLock lock = new SmartLock();
    lock.setDoorName("Front Door");
    lock.setIsLocked(true);
    System.out.println(lock.getDoorName() + " locked: " + lock.getIsLocked());
  }
}
