from copy import copy
def to3(m):
    n = copy(m)
    t = ''
    while n:
        ost = n % 3
        n = n // 3
        t = str(ost) + t   
    return t 

for i in range(1000,0,-1):
    if i % 3 != 0:
        r = to3(i) + to3((i % 3) * 4)
    else:
        r = '1' + to3(i) + '02'
    if int(r,3) < 100:
        print(i, int(r, 3))

        


    
