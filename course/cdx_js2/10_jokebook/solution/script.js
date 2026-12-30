const url = "https://v2.jokeapi.dev/joke/Programming?safe-mode&type=twopart";
const jokeContainer = document.getElementById("jokeContainer");
const getJokeBtn = document.getElementById("getJokeBtn");

function fetchJoke() {
  fetch(url)
    .then((response) => {
      if (!response.ok) throw new Error("No joke");
      return response.json();
    })
    .then((data) => {
      jokeContainer.innerHTML = `<p>${data.setup}</p><p>${data.delivery}</p>`;
    })
    .catch(() => {
      jokeContainer.innerHTML = "<p>Failed to fetch joke</p>";
    });
}

getJokeBtn.addEventListener("click", fetchJoke);
