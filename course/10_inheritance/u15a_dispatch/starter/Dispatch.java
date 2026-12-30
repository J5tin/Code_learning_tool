class Dispatch {
  static class Parent {
    void f(Parent x) {
      System.out.println("Parent.f(Parent)");
    }
  }

  static class Child extends Parent {
    @Override
    void f(Parent x) {
      System.out.println("Child.f(Parent)");
    }

    void f(Child x) {
      System.out.println("Child.f(Child)");
    }
  }

  public static void main(String[] args) {
    Child c = new Child();
    Parent p = c;
    Parent real = new Parent();
    real.f(c);
    p.f(c);
    c.f(p);
    c.f(c);
    p.f(p);
  }
}
