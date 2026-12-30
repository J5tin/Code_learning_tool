Enemy = {}
Enemy.__index = Enemy

function Enemy:new(name, health)
  local obj = {name = name, health = health or 100}
  setmetatable(obj, Enemy)
  return obj
end

function Enemy:takeDamage(amount)
  self.health = self.health - amount
  print(self.name .. " took " .. amount .. " damage!")
end

function Enemy:heal()
  self.health = math.min(100, self.health + 10)
  print(self.name .. "'s health is now " .. self.health)
end

goblin = Enemy:new("Goblin", 100)
goblin:takeDamage(30)
goblin:heal()
