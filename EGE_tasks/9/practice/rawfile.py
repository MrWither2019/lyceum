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

counter = 0
for i in open('rd.txt'):
    raw = [int(x) for x in i.split()]
    if len(raw) == len(set(raw)):
        if 3 * (max(raw) + min(raw)) <= 2 * (sum(raw) - max(raw) - min(raw)):
            counter += 1
print(counter)


