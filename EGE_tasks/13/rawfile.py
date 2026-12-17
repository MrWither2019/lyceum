from ipaddress import *

# print(len(list(ip_network('108.212.62.226/27',0).hosts())))
c = 0
net = ip_network('58.27.142.237/255.255.255.240',0)
for i in net:
    if sum(j.count('1') for j in [bin(int(x))[2:] for x in str(i).split('.')]) % 3 == 0:
        c+=1
print(c)