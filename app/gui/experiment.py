data = {"active": True, "balance": 1000}
balance=1500
new_data = (2000, "updated")

def my_function(*args):
    print("Args received:", args)

# my_function(**data)
my_function(*new_data)