inventory = {
  potion = 5,
  elixir = 3,
  sword = 1,
}

function sell_item(item, quantity)
  if inventory[item] and inventory[item] >= quantity then
    inventory[item] = inventory[item] - quantity
    print("Sold " .. quantity .. " " .. item .. "(s). Remaining: " .. inventory[item])
  else
    print("Item " .. item .. " is unavailable or not enough stock.")
  end
end

function restock_item(item, quantity)
  inventory[item] = (inventory[item] or 0) + quantity
  print("Restocked " .. quantity .. " " .. item .. "(s). Total: " .. inventory[item])
end

sell_item("potion", 2)
restock_item("potion", 5)
