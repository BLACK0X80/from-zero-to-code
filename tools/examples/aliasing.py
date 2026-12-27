a = [1, 2]
b = a
c = [1, 2]
b.append(3)
a[0] = 9
print(a, b)
print(c)
print(a is b, a is c)
