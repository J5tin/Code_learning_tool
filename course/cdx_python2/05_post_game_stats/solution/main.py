players = [
  {'name': 'Mahomes', 'yards': 400, 'touchdowns': 3},
  {'name': 'Hill', 'yards': 150, 'touchdowns': 2},
  {'name': 'Kelce', 'yards': 90, 'touchdowns': 0},
]

print([player['name'] for player in players])

players[0]['yards'] += 50
players[0]['touchdowns'] += 1

print(sum(player['yards'] for player in players) / len(players))
print(sum(player['touchdowns'] for player in players) / len(players))
