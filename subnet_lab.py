import argparse
import ipaddress
def describe(cidr):
    net=ipaddress.IPv4Network(cidr, strict=False)
    # A /31 uses both addresses on point-to-point links; a /32 identifies one address.
    first=net.network_address if net.prefixlen>=31 else net.network_address+1
    last=net.broadcast_address if net.prefixlen>=31 else net.broadcast_address-1
    return {
        'network': str(net.network_address),
        'netmask': str(net.netmask),
        'last_address': str(net.broadcast_address),
        'first_host': str(first),
        'last_host': str(last),
        'address_count': net.num_addresses,
        'host_count': net.num_addresses if net.prefixlen>=31 else net.num_addresses-2,
    }
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('cidr')
    for key,value in describe(parser.parse_args().cidr).items(): print(f'{key}: {value}')
