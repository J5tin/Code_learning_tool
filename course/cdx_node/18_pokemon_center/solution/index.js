const http = require("http");

const server = http.createServer((request, response) => {
  let status = 200;
  let content = "";

  if (request.url === "/pikachu") {
    console.log("Pika!");
    content = '<h1>Pikachu</h1><img src="https://example.com/pikachu.png" alt="Pikachu">';
  } else if (request.url === "/sylveon") {
    console.log("Sylv!");
    content = '<h1>Sylveon</h1><img src="https://example.com/sylveon.png" alt="Sylveon">';
  } else {
    status = 404;
    content = "<h1>This Pokémon is resting</h1>";
  }

  response.writeHead(status, { "Content-Type": "text/html; charset=utf-8" });
  response.end(content);
});

server.listen(3000, () => {
  console.log("The Pokémon Center is open");
});
