import copy

a = [[1, 2, 3], [4, 5, 6]]

b = copy.deepcopy(a)

b[0][0] = 99

print("b:", b)

print("a:", a)


c = copy.copy(a)

c[0][0] = 100

print("c:", c)

print("a:", a)
