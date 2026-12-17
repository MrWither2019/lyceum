# from ipaddress import *
# net = ip_network('73.148.145.65/11',0)
# print(net[-2])

# from ipaddress import *
# net = ip_network('46.29.170.214/17', 0).hosts()
# for i in reversed(list(net)):
#     okt = [int(j) for j in str(i).split('.')]
#     okt.sort()
#     if okt[-1] == okt[0] + okt[1] + okt[2]:
#         print(i)
#         break

# from ipaddress import *
# net = ip_network('111.222.0.124/255.255.224.0', 0)
# for i in reversed(list(net)):
#     b = bin(int(i))[2:].zfill(32)
#     if (b.count('0') * b.count('1')) % 2:
#         print(i,int(i),b)
#         break

# from ipaddress import *
# net = ip_network('102.162.200.51/24',0)
# print(net[-2])

c = 0
from ipaddress import *
for m in range(25,32):
    net = ip_network('192.214.116.0/' + str(m), 0).hosts()
    if bin(int(list(net)[0]))[2:].count('1') % 5 == 0:
        c += 1
    print(c)
    c = 0
