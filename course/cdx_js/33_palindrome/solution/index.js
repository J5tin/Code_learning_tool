function isPalindrome(word) {
  const lower = word.toLowerCase();
  let reversed = "";
  for (let i = lower.length - 1; i >= 0; i--) {
    reversed += lower[i];
  }
  return reversed === lower;
}

console.log(isPalindrome("Racecar"));
