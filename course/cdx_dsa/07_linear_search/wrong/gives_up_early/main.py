email_list = [
  'dwight.schrute@dundermifflin.com',
  'mgoodyear@lumonindustries.com',
  'hank@dea.gov',
  'mulder@fbi.gov',
  'buffy@sunnydale.edu'
]

def linear_search(input_list, target_value):
  for item in input_list:
    if item == target_value:
      return True
    return False
  return False

print(linear_search(email_list, 'hank@dea.gov'))
print(linear_search(email_list, 'mark.scout@lumonindustries.com'))
print(linear_search([], 'hank@dea.gov'))
