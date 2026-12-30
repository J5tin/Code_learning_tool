const car = {
  model: "Tesla",
  year: 2023,
  color: "red",
  used: "yes",
};

if (car.used) {
  console.log(`I want a ${car.color} ${car.year} ${car.model} that is used.`);
} else {
  console.log(`I want a ${car.color} ${car.year} ${car.model} that is new.`);
}
