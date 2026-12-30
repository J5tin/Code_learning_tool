class Chain<T> {
  private Node<T> head = null;

  private static class Node<T> {
    T item;
    Node<T> next;

    Node(T item, Node<T> next) {
      this.item = item;
      this.next = next;
    }
  }

  public void add(T item) {
    this.head = new Node<>(item, this.head);
  }

  public T first() {
    return this.head == null ? null : this.head.item;
  }

  public T last() {
    if (this.head == null) {
      return null;
    }
    Node<T> node = this.head;
    while (node.next != null) {
      node = node.next;
    }
    return node.item;
  }
}
