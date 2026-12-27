items = [1, 2, 3]
pair = (1, 2, 3)
items[0] = 10
items.append(4)
print(items)
print(pair)
print(items is pair, items == [10, 2, 3, 4])
