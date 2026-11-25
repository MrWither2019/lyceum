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


counter = 0
for i in [''.join(x) for x in product('1234560', repeat = 7) if x[0] != '0']:
    if i.count('6') == 1 and all([i[a] == i[a + 1] for a in range(0, 6)]):
        counter += 1
print(counter)





