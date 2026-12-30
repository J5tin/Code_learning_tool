const pig = {
  name: "Napoleon",
  type: "pig",
  age: 6,
  makeSound() {
    console.log(`${this.name} is a ${this.age} year old ${this.type} that goes oink!`);
  },
};

const sheep = {
  name: "Dolly",
  type: "sheep",
  age: 4,
  makeSound() {
    console.log(`${this.name} is a ${this.age} year old ${this.type} that goes baa!`);
  },
};

const dog = {
  name: "Balto",
  type: "dog",
  age: 9,
  makeSound() {
    console.log(`${this.name} is a ${this.age} year old ${this.type} that goes woof!`);
  },
};

pig.makeSound();
sheep.makeSound();
dog.makeSound();
