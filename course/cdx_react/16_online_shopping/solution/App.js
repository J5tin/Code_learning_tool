import { useState } from "react";

function ShoppingItem({ name }) {
  const [quantity, setQuantity] = useState(0);

  function handleIncrease() {
    setQuantity(quantity + 1);
  }

  function handleDecrease() {
    if (quantity > 0) {
      setQuantity(quantity - 1);
    }
  }

  return (
    <div className="item">
      <strong>{name}</strong>
      <button onClick={handleDecrease}>-</button>
      <span>{quantity}</span>
      <button onClick={handleIncrease}>+</button>
    </div>
  );
}

export default function App() {
  return (
    <div>
      <h2>Shopping List</h2>
      <ShoppingItem name="bananas" />
      <ShoppingItem name="bread" />
      <ShoppingItem name="milk" />
    </div>
  );
}
