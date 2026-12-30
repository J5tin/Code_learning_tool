const fs = require("fs");

fs.readFile("diary.txt", (err, data) => {
  if (err) {
    console.error("Error reading the diary:", err);
    return;
  }
  console.log(data);
});
