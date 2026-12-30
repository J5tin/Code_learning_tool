const os = require("os");
const path = require("path");

console.log(os.platform());
console.log("/home/mei/notes/todo.txt" + (path.basename("") || "!"));
