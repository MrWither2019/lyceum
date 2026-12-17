from itertools import product
counter = 0
for i in product("0123456",repeat = 5):
    if i[0] != '0':
        if i.count('6') == 1:
            if all([i[j] != i[j + 1] for j in range(4)]):
                counter += 1
print(counter)