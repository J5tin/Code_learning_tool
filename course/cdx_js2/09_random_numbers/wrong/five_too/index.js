function randomNumberPromise() {
  return new Promise((resolve, reject) => {
    const number = Math.floor(Math.random() * 10) + 1;
    if (number <= 5) {
      resolve("Resolved");
    } else {
      reject("Rejected");
    }
  });
}

randomNumberPromise()
  .then((text) => console.log(text))
  .catch((text) => console.log(text));
