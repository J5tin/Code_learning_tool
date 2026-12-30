/** Given: slow jobs. The tests replace this file with one that watches you. */
class Work {
  static int dates(int month) {
    return month * 2;
  }

  static int budget(int month) {
    return 100 + month;
  }

  static int flight(int dates, int budget) {
    return dates + budget;
  }

  static int hotel(int dates, int budget) {
    return dates * 3 + budget;
  }

  static int total(int flight, int hotel) {
    return flight + hotel;
  }
}
