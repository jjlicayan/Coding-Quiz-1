import math
n = int(input())
chest = {}

for i in range(n):
    item = input()
    item_name, amount = item.split(" ")
    if (item_name in chest.keys()):
        chest[item_name] += int(amount)
    else:
        chest[item_name] = int(amount)

for item, amount in chest.items():
        stack = math.ceil(amount/64)
        print(item, stack)