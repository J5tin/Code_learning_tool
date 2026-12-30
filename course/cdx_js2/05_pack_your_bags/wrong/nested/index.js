const planVacation = (destinationOne, destinationTwo, ...moreDestinations) => {
  return [destinationOne, destinationTwo, moreDestinations]; // ...moreDestinations
};

console.log(planVacation("Kyoto", "Penang", "Oslo", "Lima"));
