counter = 0
for j in open('table.txt'):
    s = j.split()
    a3 = [i for i in s if s.count(i) == 3]
    a2 = [i for i in s if s.count(i) == 2]
    a1 = [i for i in s if s.count(i) == 1]
    if len(a3) == 3 and len(a2) == 2 and (max(a3[0], a2[0]) > max(a1)) and len(a1) == 2:
        counter += 1
print(counter)