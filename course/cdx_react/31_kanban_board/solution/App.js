import { useState } from "react";

const columns = [
  { status: "todo", title: "To Do" },
  { status: "doing", title: "In Progress" },
  { status: "done", title: "Done" },
];
const start = [
  { id: 1, title: "Buy milk", status: "todo" },
  { id: 2, title: "Learn React", status: "doing" },
  { id: 3, title: "Sleep", status: "todo" },
];

function Task({ task, move }) {
  return (
    <div className="task">
      <p>{task.title}</p>
      <select value={task.status} onChange={(e) => move(task.id, e.target.value)}>
        {columns.map((column) => <option key={column.status} value={column.status}>{column.title}</option>)}
      </select>
    </div>
  );
}

export default function App() {
  const [tasks, setTasks] = useState(start);

  function move(id, status) {
    setTasks(tasks.map((task) => (task.id === id ? { ...task, status } : task)));
  }

  return (
    <div>
      {columns.map((column) => (
        <div className="column" key={column.status}>
          <h2>{column.title}</h2>
          {tasks.filter((task) => task.status === column.status).map((task) => (
            <Task key={task.id} task={task} move={move} />
          ))}
        </div>
      ))}
    </div>
  );
}
