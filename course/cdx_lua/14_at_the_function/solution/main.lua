player = {name = "Mei", speed = 10, x = 120, y = 5}

function boostSpeed(player)
  if player.x > 100 and player.y < 50 then
    player.speed = player.speed + 10
  end
end

boostSpeed(player)
print(player.speed)
