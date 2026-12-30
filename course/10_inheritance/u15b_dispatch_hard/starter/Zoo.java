class Zoo {
  static class Animal {
    static String kind() {
      return "animal";
    }

    String name() {
      return "nobody";
    }

    String intro() {
      return "I am " + this.name();
    }

    String meet(Object o) {
      return "meets something";
    }
  }

  static class Dog extends Animal {
    static String kind() {
      return "dog";
    }

    @Override
    String name() {
      return "Rex";
    }

    String meet(Dog d) {
      return "meets a dog";
    }
  }

  public static void main(String[] args) {
    Dog dog = new Dog();
    Animal a = dog;
    System.out.println(a.intro());
    System.out.println(dog.meet(dog));
    System.out.println(dog.meet("x"));
    System.out.println(a.meet(dog));
    System.out.println(dog.meet(a));
    System.out.println(a.kind() + " " + dog.kind());
  }
}
