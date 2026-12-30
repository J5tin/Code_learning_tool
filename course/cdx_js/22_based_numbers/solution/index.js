const myNumber = 30;
let n = myNumber;
let binary = "";

while (n >= 1) {
  binary = (n % 2) + binary;
  n = Math.floor(n / 2);
}

console.log(binary);
