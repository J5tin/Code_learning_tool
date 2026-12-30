class FileItem {
  String fileName;
  int fileSize;
  String owner;

  FileItem(String fileName, int fileSize, String owner) {
    this.fileName = fileName;
    this.fileSize = fileSize;
    this.owner = owner;
  }

  // Write the getter here
}

class SharedFile extends FileItem {
  String sharedWith;

  SharedFile(String fileName, int fileSize, String owner, String sharedWith) {
    super(fileName, fileSize, owner);
    this.sharedWith = sharedWith;
  }

  void showDetails() {
    // Print the line here
  }
}

public class Main {
  public static void main(String[] args) {
    new SharedFile("plan.pdf", 2048, "Roger", "Team").showDetails();
  }
}
