const fs = require("fs");

fs.readFile("diary.txt", "utf8", (err, data) => {
  if (err) {
    console.error("Error reading the diary:", err);
    return;
  }
  console.log(data);
});
