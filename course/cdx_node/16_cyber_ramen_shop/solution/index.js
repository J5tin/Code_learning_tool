const http = require("http");

const server = http.createServer((request, response) => {
  response.writeHead(200, { "Content-Type": "text/plain; charset=utf-8" });
  response.write("Welcome to Neon Noodles!\n");
  response.write("LATE NIGHT MENU\n");
  response.write("1. Quantum Truffle Ramen\n");
  response.write("2. Cybernetic Egg Ramen\n");
  response.write("3. Glowing Scallion Ramen\n");
  response.end();
});

server.listen(3000, () => {
  console.log("Neon Noodles is open!");
});
