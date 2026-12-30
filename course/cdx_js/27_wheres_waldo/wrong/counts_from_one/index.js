const characters = ["Wilma", "Fritz", "Odlaw", "Woof", "Wizard", "Waldo", "Wenda"];

if (characters.includes("Waldo")) {
  console.log("Found Waldo at index " + (characters.indexOf("Waldo") + 1));
} else {
  console.log("Not Found");
}
