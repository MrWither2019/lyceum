def f(x):
    r = 7 * 9**210 + 6 * 9**110 - x
    res = ''
    while r:
        res = res + str(r % 9)
        r = r // 9
    return res
for i in range(0,2401):
    if f(i).count('0') == 100:
        print(i)
