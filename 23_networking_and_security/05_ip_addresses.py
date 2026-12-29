"""Look at IP addresses with the ipaddress module."""

import ipaddress

for text in ("192.168.1.10", "8.8.8.8", "127.0.0.1", "::1"):
    address = ipaddress.ip_address(text)
    if address.is_loopback:
        kind = "this computer"
    elif address.is_private:
        kind = "private network"
    else:
        kind = "public internet"
    print(f"{text:<14}IPv{address.version}  {kind}")
