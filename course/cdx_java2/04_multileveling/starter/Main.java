class Notification {
  String message;
  String timestamp;

  Notification(String message, String timestamp) {
    this.message = message;
    this.timestamp = timestamp;
  }
}

class PushNotification extends Notification {
  String appName;

  PushNotification(String message, String timestamp, String appName) {
    super(message, timestamp);
    this.appName = appName;
  }
}

// Write your class here

public class Main {
  public static void main(String[] args) {
    // Make alert here

    System.out.println(alert.appName + " [Priority: " + alert.priority + "]");
    System.out.println(alert.message);
    System.out.println(alert.timestamp);
  }
}
