Spell = {}
Spell.__index = Spell

function Spell:new(name, damage)
  return setmetatable({name = name, damage = damage}, Spell)
end

Enemy = {}
Enemy.__index = Enemy

function Enemy:new(name, hp)
  return setmetatable({name = name, hp = hp}, Enemy)
end

function Enemy:takeDamage(amount)
  self.hp = self.hp - amount
  print(self.name .. " took " .. amount .. " damage. HP is now " .. self.hp)
end

Player = {}
Player.__index = Player

function Player:new(name)
  return setmetatable({name = name, spells = Spell}, Player)
end

function Player:learnSpell(spell)
  self.spells[spell.name] = spell
end

function Player:castSpell(name, enemy)
  local spell = self.spells[name]
  if spell then
    enemy:takeDamage(spell.damage)
  else
    print(self.name .. " hasn't learned " .. name)
  end
end

mei = Player:new("Mei")
orc = Enemy:new("Orc", 50)
mei:castSpell("Fireball", orc)
mei:learnSpell(Spell:new("Fireball", 30))
mei:castSpell("Fireball", orc)
