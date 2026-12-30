const http = require("http");

let visitors = 0;

const server = http.createServer((request, response) => {
  if (request.method === "GET") {
    visitors++;
    response.end(`Visitors: ${visitors}`);
  } else {
    response.writeHead(405);
    response.end();
  }
});

server.listen(3000, () => {
  console.log("Counting visitors at http://localhost:3000");
});
