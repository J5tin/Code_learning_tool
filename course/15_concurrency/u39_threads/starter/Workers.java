class Workers {
  static void runAll(Runnable[] jobs) throws InterruptedException {
    for (Runnable job : jobs) {
      job.run();
    }
  }
}
