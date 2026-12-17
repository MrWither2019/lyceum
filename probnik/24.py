s = (open('24.txt')).readline()
longest = 0
index = 0
for i in range(len(s)):
    if s[i].isalpha:
        j = i + 1
        while True:
            if j < len(s) and s[j] != '':
                if s[j].isalpha():
                    if longest < j - i:
                            longest = j - i
                            index = i
                    break 
                else:
                    j += 1
print(index)

        