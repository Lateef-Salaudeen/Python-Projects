import ipaddress


def main():
    print("=== Subnet Calculator ===")
    user_input = input("Enter IP address with prefix (example 192.168.1.10/24): ").strip()

    try:
        interface = ipaddress.IPv4Interface(user_input)
    except ValueError:
        print("Invalid input. Please use this format: 192.168.1.10/24")
        return

    network = interface.network

    if network.prefixlen <= 30:
        first_host = network.network_address + 1
        last_host = network.broadcast_address - 1
        usable_hosts = network.num_addresses - 2
    else:
        first_host = network.network_address
        last_host = network.broadcast_address
        usable_hosts = network.num_addresses

    print()
    print(f"IP address:        {interface.ip}")
    print(f"Network address:   {network.network_address}")
    print(f"Subnet mask:       {network.netmask}")
    print(f"Broadcast address: {network.broadcast_address}")
    print(f"First usable host: {first_host}")
    print(f"Last usable host:  {last_host}")
    print(f"Usable hosts:      {usable_hosts}")


if __name__ == "__main__":
    main()
