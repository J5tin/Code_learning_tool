import datetime, bday_messages

today = datetime.date.today()
my_next_birthday = datetime.date(today.year, 4, 5)
if my_next_birthday < today:
  my_next_birthday = datetime.date(today.year + 1, 4, 5)
days_away = today - my_next_birthday

if my_next_birthday == today:
  print(bday_messages.random_message)
else:
  print(f'My next birthday is {days_away.days} days away!')
