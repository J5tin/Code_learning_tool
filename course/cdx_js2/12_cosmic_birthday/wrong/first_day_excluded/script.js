const url = "https://api.nasa.gov/planetary/apod?api_key=DEMO_KEY&date=";
const container = document.getElementById("apod-container");
const errorMessage = document.getElementById("error-message");

async function showPicture() {
  const birthday = document.getElementById("birthday").value;
  if (birthday < "1995-06-16") {
    errorMessage.innerText = "Please choose a date from June 16, 1995";
    return;
  }
  errorMessage.innerText = "";

  const response = await fetch(url + birthday);
  if (response.ok === null) {
    errorMessage.innerText = "Could not load the picture";
    return;
  }
  const data = await response.json();
  container.innerHTML = `<img src="${data.hdurl}" alt="${data.title}"><h2>${data.title}</h2>`;
}

document.getElementById("fetchBtn").addEventListener("click", showPicture);
