my_dice = {"title": "Name of the Wind", 'author': 'Ray Divine'}

name = next(iter(my_dice))
print(name)
string = 'Name of the Wind'
string2 = 'Name of the Winds'
for key, value in my_dice.items():
    if string == value:
        print("it's there")
        print(value)
    if string2 == value:
        print("It's there 2")
        print(value)

def print_value(value):
    print(value)

name = print_value

name(2)