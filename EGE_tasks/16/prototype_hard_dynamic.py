#две функции
g = [0] * 44000
f = [0] * 44000
for n in range(43000):
    if n <= 9: g[n] = 3 * n
    if n > 9: g[n] = g[n - 4] + 2
    if n >=3:
        f[n] = g[n-1] + g[n - 3]
print(f[42999])
    