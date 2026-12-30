const fs = require("fs");

fs.writeFile("diary.txt", "", (err) => {
  if (err) {
    console.error("Error deleting the diary");
    return;
  }
  console.log("Diary deleted!");
});
