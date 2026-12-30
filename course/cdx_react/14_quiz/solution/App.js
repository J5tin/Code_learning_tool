import { useState } from "react";

const start = ["What is the meaning of life?", "Do fish get thirsty?"];

function Question({ question }) {
  return <p>{question}</p>;
}

export default function App() {
  const [questions, setQuestions] = useState(start);

  return (
    <div>
      {questions.map((question) => <Question key={question} question={question} />)}
      <button onClick={() => setQuestions([...questions, "Who let the dogs out?"])}>Add</button>
    </div>
  );
}
