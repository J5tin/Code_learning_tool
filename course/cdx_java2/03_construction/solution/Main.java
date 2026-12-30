class SecurityAlert {
  String alertType;
  int severity;
  String timestamp;

  SecurityAlert(String alertType, int severity, String timestamp) {
    this.alertType = alertType;
    this.severity = severity;
    this.timestamp = timestamp;
  }
}

class MalwareAlert extends SecurityAlert {
  String malwareName;

  MalwareAlert(String alertType, int severity, String timestamp, String malwareName) {
    super(alertType, severity, timestamp);
    this.malwareName = malwareName;
  }
}

public class Main {
  public static void main(String[] args) {
    MalwareAlert alert = new MalwareAlert("Trojan Detected", 9, "11:45PM", "DarkComet");
    System.out.println(alert.alertType + " | " + alert.severity + " | "
        + alert.timestamp + " | " + alert.malwareName);
  }
}
