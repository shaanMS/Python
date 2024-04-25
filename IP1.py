import ipaddress

def is_private_ip(ip):
    return ipaddress.ip_address(ip).is_private

print(is_private_ip('192.168.1.1'))  # True
print(is_private_ip('8.8.8.8'))       # False
