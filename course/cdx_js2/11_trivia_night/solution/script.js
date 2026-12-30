const url = "https://opentdb.com/api.php?amount=10";
const quiz = document.getElementById("quiz");
const startBtn = document.getElementById("startBtn");

async function fetchTriviaQuestions() {
  const response = await fetch(url);
  if (!response.ok) {
    throw new Error("Failed to fetch trivia questions");
  }
  const data = await response.json();
  return data.results;
}

startBtn.addEventListener("click", async () => {
  const questions = await fetchTriviaQuestions();
  questions.forEach((item, index) => {
    const p = document.createElement("p");
    p.innerText = `${index + 1}. ${item.question}`;
    quiz.append(p);
  });
});
