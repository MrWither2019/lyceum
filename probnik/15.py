def f(a):
    return all([(x % 128 == 0) <= ((x % a != 0) <= (x % 80 != 0)) for x in range(1,1000)])

for A in range(10000,0,-1):
    if f(A):
        print(A)
            
