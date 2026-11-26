# counter = 0
# for i in open('levth.txt'):
#     a = [int(x) for x in i.split()]
#     if all(    [len(str(x)) == 2 for x in a]   ) ^ all(    [x % 5 != 0 for x in a]    ):
#         counter += 1
# print(counter)

# counter = 0
# for i in open('st.txt'):
#     a = [int(x) for x in i.split()]
#     a1 = [x for x in a if a.count(x) == 1]
#     m = a.count(max(a))
#     st = (m == 4 or m == 3) and len(a1) == 8 - m
#     if len(a1) > 0:
#         a1.sort()
#         nd = (a1[0] + a1[-1]) <= sum(a1[1:-1])
#     else: nd = 0
#     if nd and st:
#         counter += 1
# print(counter)


# for i in open('nd.txt'):
#     a = [int(x) for x in i.split()]
#     a2 = [x for x in a if a.count(x) == 2]
#     a3 = [x for x in a if a.count(x) == 3]
#     if len(a2) == 2 and len(a3) == 3 and 2 * sum(a2 + a3) > sum(a):
#         print(sum(a))

# for index,i in enumerate(open('fth.txt')):
#     a = [int(x) for x in i.split()]
#     if len(set(a)) != len(a):
#         nep = [x for x in a if a.count(x) == 1]
#         pov = [x for x in a if a.count(x) > 1]
#         if sum(pov) > sum(nep) and sum(a) % 2 != 0:
#             print(index + 1)

# for i in open('ffth.txt'):
#     a = [int(x) for x in i.split()]
#     a.sort()
#     if sum(a) % 2 == 0 and a[-1]**2 > a[0] * a[-1] and str(sum([x for x in a if x < 90]))[-1] == '4':
#         print(sum(a))
#         break

# counter = 0
# for index, i  in enumerate(open('sxth.txt')):
#     a = sorted([int(x) for x in i.split()])
#     if (a[0] + a[-1]) ** 2 > a[1]**3 + a[2]** 3 and a[0] + a[-1] != a[1] + a[2]:
#         counter += 1 + index
# print(counter)

# for i in open('svth.txt'):
#     a = [int(x) for x in i.split()]
#     if a == sorted(a) and len([x for x in a if x % 2 == 0]) == len([x for x in a if x % 2 != 0]) and len(a) == len(set(a)):
#         print(sum(a))

# for i in open('eith.txt'):
#     a = [int(x) for x in i.split()]
#     if len(a) == len(set(a)) and sum([x for x in a if x % 2==0])**2 > sum(x**3 for x  in a if x % 2 != 0):
#         print(sum(a))

for i in open('nth.txt'):
    a = [int(x) for x  in i.split()]
    if a == sorted(a, reverse=True) and len(a) == len(set(a)) and (a[0] + a[-1]) / 2 > sum(a[1:-1]) / 5:
        print(sum(a))
        breaks