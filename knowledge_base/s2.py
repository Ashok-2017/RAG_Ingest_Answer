d = {"name": "Kat", "age": 21}


print(d["name"])

print(d.get("son"))


del d["age"]

print(d)

val = d.pop("name")

print(val)

print(d)


a = {"name": "Vikram", "age": 4}

val = a.popitem()

print(val)
