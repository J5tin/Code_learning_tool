import { useState } from "react";

const empty = { name: "", email: "", pet: "cat", notes: "" };

export default function App() {
  const [form, setForm] = useState(empty);

  function handleChange(e) {
    setForm({ ...empty, [e.target.name]: e.target.value });
  }

  function handleSubmit(e) {
    e.preventDefault();
    console.log(form);
    setForm(empty);
  }

  return (
    <form onSubmit={handleSubmit}>
      <input name="name" value={form.name} onChange={handleChange} placeholder="Your name" />
      <input name="email" type="email" value={form.email} onChange={handleChange} placeholder="Email" />
      <select name="pet" value={form.pet} onChange={handleChange}>
        <option value="cat">Cat</option>
        <option value="dog">Dog</option>
      </select>
      <textarea name="notes" value={form.notes} onChange={handleChange} />
      <button type="submit">Adopt</button>
    </form>
  );
}
