Player = {
  name = "Link",
  x = 0,
  y = 0,
  color = "green",
  health = 100,
}

function Player:greet()
  print("Hey, " .. "Link" .. "!")
end

Player:greet()
