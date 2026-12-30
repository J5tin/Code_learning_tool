const http = require("http");

const server = http.createServer((request, response) => {
  response.end("Hello from my server!");
});

server.listen(8080, () => {
  console.log("Server is running");
});
