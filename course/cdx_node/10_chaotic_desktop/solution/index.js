const path = require("path");

const desktop = "/home/mei/Desktop";
const files = ["todo.txt", "png-notes.md", "screenshot.PNG", "cat.jpg", "meme.gif"];

const endings = [".png", ".jpg", ".gif"];
const first = files.find((file) => endings.includes(path.extname(file).toLowerCase()));

if (first) {
  console.log("First picture:", path.join(desktop, first));
} else {
  console.log("No pictures found");
}
