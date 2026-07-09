inventory = ["apples", "bananas", "oranges"]

inventory.append("grapes")

inventory.remove("bananas")

item = "oranges"

if item in inventory:
    print(f"{item} are in stock")
else:
    print(f"{item} are out of stock")

for item in inventory:
    print(f"- {item}")
