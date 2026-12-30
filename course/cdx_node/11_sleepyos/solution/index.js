const os = require("os");

function uptimeMessage(seconds) {
  const hours = Math.floor(seconds / 3600);
  const minutes = Math.floor((seconds % 3600) / 60);
  const rest = Math.floor(seconds % 60);
  return `I have been awake for ${hours} hours, ${minutes} minutes and ${rest} seconds.`;
}

console.log(uptimeMessage(os.uptime()));
if (os.uptime() > 60 * 60 * 24 * 7) {
  console.log("I am so sleepy...");
}
