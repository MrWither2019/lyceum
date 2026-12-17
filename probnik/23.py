
counter = 0
def f(n, way):
    if n == 2:
        if 16 in way:
            return 1
        else:
            return 0
    if n < 2:
        return 0
    return f(n - 2, way + [n]) + f(n // 2, way + [n])

print(f(48, []))
    
    