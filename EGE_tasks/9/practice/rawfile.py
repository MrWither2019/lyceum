# counter = 0
# for i in open('st.txt'):
#     row = [int(x) for x in i.split()]
#     if len(row) == len(set(row)):
#         if (sum(row) / 5)**2 < (max(row) * min(row)):
#             counter += 1
# print(counter)

# counter = 0
# for i in open('nd.txt'):
#     row = [int(x) for x in i.split()]
#     if len(row) == len(set(row)):
#         k2 = 0
#         k1 = 0
#         a2 = 0
#         a1 = 0
#         for i in row:
#             if i % 2 == 0:
#                 k2 += i
#                 a2 += 1
#             else:
#                 k1 += i
#                 a1 += 1
#         if k2 < k1 and a2 > a1:
#             counter += 1
# print(counter)

# counter = 0
# for i in open('rd.txt'):
#     raw = [int(x) for x in i.split()]
#     if len(raw) == len(set(raw)):
#         if 3 * (max(raw) + min(raw)) <= 2 * (sum(raw) - max(raw) - min(raw)):
#             counter += 1
# print(counter)

# counter = 0
# for i in enumerate(open('na.txt')):
#     a = [int(x) for x in i[1].split()]
#     a3 = [x for x in a if a.count(x) == 3]
#     a1 = [x for x in a if a.count(x) == 1]
#     if len(a3) == 3 and len(a1) == 4 and sum(a1) / 4 <= a3[0]:
#         print(i[0] + 1, sum(a))

# counter = 0
# for i in open("fth.txt"):
#     a = [int(x) for x in i.split()]
#     a3 = [x for x in a if a.count(x) == 3]
#     a1 = [x for x in a if a.count(x) == 1]
#     avg1 = sum(a1) / len(a1)
#     if len(a3) == 3 and len(a1) == 4 and avg1 <= a3[0]:
#         counter += 1
# print(counter)


# for i in open('ffth.txt'):
#     a = [int(x) for x in i.split()]
#     a2 = [x for x in a if a.count(x) == 2]
#     a1 = [x for x in a if a.count(x) == 1]
#     if len(set(a2)) == 2 and len(a1) == 3 and max(a) not in a2:
#         print(sum(a))
#         break

# counter = 0
# for i in open('sxth.txt'):
#     a = [int(x) for x in i.split()]
#     a2 = [x for x in a if a.count(x) == 2]
#     a1 = [x for x in a if a.count(x) == 1]
#     avg2 = sum(a2) / len(a2) if len(a2) != 0 else 1
#     avg_all = sum(a) / 7
#     if len(set(a2)) == 2 and len(a1) == 3 and avg2 < avg_all:
#         counter += 1
# print(counter)

# counter = 0
# for i in open('snth.txt'):
#     a = [int(x) for x in i.split()]
#     a.sort()
#     if a[0] + a[3] == a[1] + a[2] and a[-1] < sum(a[0:3]):
#         counter += 1
# print

# counter = 0
# for i in open('eith.txt'):
#     a = [int(x) for x in i.split()]
#     a.sort()
#     if a[3] < sum(a[0:3]) and len(set(a)) == 3:
#         counter += 1
# print(counter)

counter = 0
for i in open('EGE_tasks/9/practice/last.txt'):
    a = [int(x) for x in i.split()]
    a3 = [x for x in a if a.count(x) == 3]
    a1 = [x for x in a if a.count(x) == 1]
    if len(a3) == 3 and len(a1) == 3 and sum(a3) > sum(a1):
        counter += 1
print(counter)

