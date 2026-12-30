const fs = require("fs");
const os = require("os");
const path = require("path");

const affirmations = [
  "You can do hard things.",
  "Small steps count.",
  "Your bugs do not define you.",
];

const file = path.join(os.homedir(), "daily-affirmation.txt");
const pick = affirmations[Math.floor(Math.random() * affirmations.length)];

fs.writeFile(file, affirmations.join(), (err) => {
  if (err) {
    console.error("Error:", err);
  } else {
    console.log("Saved to", file);
  }
});
