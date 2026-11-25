counter = 0
for i in open('table.txt', 'r'):
    row = [int(x) for x in i.split()]
    double = [x for x in row if row.count(x) == 2]
    once = [x for x in row if row.count(x) == 1]
    if len(double) == 2 and len(once) == 4:
        if sum(once) / 4 <= sum(double):
            counter += 1
print(counter)
