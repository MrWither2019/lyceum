from itertools import *

# res = [''.join(x) for x in product("АЕЛПРЬ", repeat=5)]
# for i in range(1,len(res) ,2):
#     if res[i][0] != 'Ь' and res[i][0] != 'Р' and res[i].count('Л') >= 2: print(i + 1, res[i])

# res = [''.join(x) for x in product("EINSVX", repeat=8)]
# i = 0
# counter = 0
# while res[i] != 'SIXSEVEN':
#     if (res[i].count('I') + res[i].count('E')) == 2:
#         counter += 1
#     i += 1
# print(counter)

# counter = 0
# for i in [''.join(x) for x in permutations("ЭКЗАМЕН")]:
#     if not i[0] in 'ЭАЕ' and not i[-1] in 'КЗМН': counter += 1
# print(counter)


# counter = 0
# for i in [''.join(x) for x in product('1234560', repeat = 7) if x[0] != '0']:
#     if i.count('6') == 1 and all([i[a] == i[a + 1] for a in range(0, 6)]):
#         counter += 1
# print(counter)

# for i in enumerate(product('ЕЛНОСЦ', repeat = 6)):
#     w = ''.join(i[1])
#     if w[0] not in 'ЦН' and w.count('Ц') == 1 and w.count('Н') == 1:
#         print(i[0] + 1, w)

# counter = 0
# for index, w in enumerate([''.join(i) for i in product('ВЕКОТЦ', repeat = 6)]):
#     if index % 2 == 0 and all(i not in 'ВЕК' for i in w) and w.count('Т') == 2 and w.count('Ц') == 1:
#         print(index, w)
#         counter += 1
#
# print(counter)

# for index, w in enumerate([''.join(i) for i in product('АЕЛНПР', repeat = 6)]):
#     if index % 2 == 0 and all(j not in 'ПР' for j in w) and w.count('А') == 2 and w.count('Н') == 1:
#         print(w, index + 1)

# counter = 0
# for n in [''.join(i) for i in product('0123456789aaa', repeat = 6) if i[0] != '0']:
#     if n.count('0') >= 2 and any([n[i] == 'a' and n[i + 1] == 'a' for i in range(5)]) and n.count('a') == 2 :
#         counter += 1
# print(counter)








