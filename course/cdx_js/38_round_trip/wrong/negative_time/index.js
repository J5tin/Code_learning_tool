const ticket = {
  name: "Mei",
  from: "Singapore",
  to: "Tokyo",
  businessClass: false,
  leaveTime: 22,
  arriveTime: 5,
  upgrade() {
    if (this.businessClass) {
      console.log("Already business class!");
    } else {
      this.businessClass = true;
      console.log("Ticket upgraded!");
    }
  },
  flightTime() {
    let hours = this.arriveTime - this.leaveTime;
    if (hours < -24) {
      hours += 24;
    }
    console.log(hours + " hours");
  },
};

ticket.upgrade();
ticket.upgrade();
ticket.flightTime();
