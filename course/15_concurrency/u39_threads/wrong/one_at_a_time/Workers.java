class Workers {
  static void runAll(Runnable[] jobs) throws InterruptedException {
    Thread[] threads = new Thread[jobs.length];
    for (int i = 0; i < jobs.length; i++) {
      threads[i] = new Thread(jobs[i]);
      threads[i].start(); threads[i].join();
    }
    for (Thread thread : threads) {
      thread.join();
    }
  }
}
