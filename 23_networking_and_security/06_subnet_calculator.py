"""Details of a network and its smaller parts."""

import ipaddress

network = ipaddress.ip_network("192.168.10.0/26")
hosts = list(network.hosts())

print("mask:     ", network.netmask)
print("hosts:    ", hosts[0], "to", hosts[-1], f"({len(hosts)})")
print("broadcast:", network.broadcast_address)
print("split:    ", *network.subnets(new_prefix=28))
print("contains 192.168.10.70:", ipaddress.ip_address("192.168.10.70") in network)
