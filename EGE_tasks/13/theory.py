from ipaddress import *

ip = ip_address('10.172.1.255')
net = ip_network('10.72.1.73/255.255.255.0',0) # <---- 0 ОБЯЗАТЕЛЬНО

# без учета ведущих нулей (НЕ правильно!!!!!)
# new_ip = bin(int(ip))[2:]
# print(new_ip)

new_ip = bin(int(ip))[2:].zfill(32)
print(new_ip)

print(ip in net)
print(net.network_address, '    ',net[0])
print(net.broadcast_address, '  ', net[-1])
print(vars(net))
print(net.num_addresses)

print(list(net.hosts())[0:10])



