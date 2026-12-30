PowerUp = {bonus = 5, duration = 10}

SpeedBoost = setmetatable({bonus = 15, duration = 10}, {__index = PowerUp})
Shield = setmetatable({duration = 20}, {__index = PowerUp})

print(SpeedBoost.bonus, SpeedBoost.duration)
print(Shield.bonus, Shield.duration)
