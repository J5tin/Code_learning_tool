const fs = require("fs");

const message = "Someday you will laugh about this.";

fs.appendFile("diary.txt", message, (err) => {
  if (err) {
    console.error("Error rewriting the diary:", err);
  } else {
    console.log("Diary rewritten!");
  }
});
