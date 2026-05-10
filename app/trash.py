check = ""
if not check:
    print('no content')


check = {"name": "Zharon", "Age": 47}

check['DOB'] = '03/23/1979'

print(check)

mine = ['hi', 'boo', 'sorry']

if any(x == 'hi' for x in mine) :
    print("hi")
else:
    print("bye")

data = {"Zharon": [47, 'white'], 'Alex': []}

if any(not x for x in data.values()):
    print("Fuck my life")
