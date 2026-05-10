check = { "data": {"name": "Zharon", "age": 47, "DOB": "03/23/1979"}}

key = next(iter(check))
length = len(check.get(key, None))

print(length)