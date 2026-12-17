from itertools import product
c = list(product('АБВ', repeat=3))
res = [''.join(x) for x in c]
print(res)