from ipaddress import * 

net = ip_network('145.67.160.123/29', 0) # <---- 0 ОБЯЗАТЕЛЬНО
ip = ip_address('145.67.160.125')

print(net.netmask)
print(net.num_addresses)

for i in net.hosts():
    print(i)
