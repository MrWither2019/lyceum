from ipaddress import *
for i in range(1,32):
    net = ip_network('1.100.224.252/'+str(i),0)
    if '1.100.224.0' in str(net):
        print(str(net))
