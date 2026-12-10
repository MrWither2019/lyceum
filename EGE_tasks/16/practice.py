# f = [0] * 4000
# for n in range(3900):
#     if n == 1: f[n] = 1
#     if n > 1: f[n] = n * f[n-1]
# print( (f[3038] + 5 * f[3037]) / f[3036] )

# f = [0] * 40000
# for n in range(39000):
#     if n == 1: f[n] = 1
#     if n > 1: f[n] = (n-1) * f[n-1]
# print( (3*f[32028] - f[32027]) / f[32026] )

# f = [0] * 40000
# g = [0] * 40000
# for n in range(39000):
#     if n <= 20:
#         g[n] = n + 2
#     if n > 20:
#         g[n] = g[n-3] + 1
#     if n >= 3:
#         f[n] = 3 * g[n - 3] + 7 
# print(f[37811])

#f = [0] * 25000
#g = [0] * 25000
# for n in range(24000,0,-1):
#     if n >= 22560:
#         g[n] = n / 23 + 33
#     if n < 22560:
#         g[n] = g[n + 11] - 4
# for n in range(24000):
#     if n < 21:
#         f[n] = 10 * (g[n-7] - 36)
#     if n >= 21:
#         f[n] = f[n-8] + 1095
# print(f[548])

# f = [0] * 300000
# for n in range(290000):
#     f[n] = 3 if n < 10 else (n + 4) * f[n-5]
# print( (f[257487] /683 + 67*f[257477])/f[257472] )



