
import psutil
import socket


def get_network_interfaces():

    interfaces = {}

    addresses = psutil.net_if_addrs()
    stats = psutil.net_if_stats()
    traffic = psutil.net_io_counters(pernic=True)

    for interface, address_list in addresses.items():

        interface_data = {
            "name": interface,
            "ipv4": None,
            "ipv6": None,
            "mac": None,
            "is_up": False,
            "speed": 0,
            "bytes_sent": 0,
            "bytes_received": 0
        }

        for address in address_list:

            if address.family == socket.AF_INET:
                interface_data["ipv4"] = address.address

            elif address.family == socket.AF_INET6:
                interface_data["ipv6"] = address.address

            elif address.family == psutil.AF_LINK:
                interface_data["mac"] = address.address

        if interface in stats:
            interface_data["is_up"] = stats[interface].isup
            interface_data["speed"] = stats[interface].speed

        if traffic and interface in traffic:
            interface_data["bytes_sent"] = traffic[interface].bytes_sent
            interface_data["bytes_received"] = traffic[interface].bytes_recv

        interfaces[interface] = interface_data

    return interfaces


if __name__ == "__main__":

    print("===== NETPULSE NETWORK INTERFACE MONITOR =====")

    network_data = get_network_interfaces()

    for name, data in network_data.items():

        print("\nInterface:", name)
        print("IPv4:", data["ipv4"])
        print("IPv6:", data["ipv6"])
        print("MAC:", data["mac"])
        print("Status:", "Connected" if data["is_up"] else "Disconnected")
        print("Speed:", data["speed"], "Mbps")

        print(
            "Data Sent:",
            round(data["bytes_sent"] / (1024 ** 2), 2),
            "MB"
        )

        print(
            "Data Received:",
            round(data["bytes_received"] / (1024 ** 2), 2),
            "MB"
        )
