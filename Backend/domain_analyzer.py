
import socket
import ipaddress


def get_ip_addresses(domain):
    try:
        results = socket.getaddrinfo(domain, None)

        addresses = set()

        for result in results:
            ip = result[4][0]
            addresses.add(ip)

        return addresses

    except socket.gaierror:
        return None


def identify_ip_version(ip):
    address = ipaddress.ip_address(ip)

    if address.version == 4:
        return "IPv4"
    else:
        return "IPv6"


def display_results(domain, addresses):
    print("\nDomain:", domain)

    if not addresses:
        print("No IP addresses found.")
        return

    for ip in sorted(addresses):
        version = identify_ip_version(ip)
        print(f"{version}: {ip}")


def main():
    domain = input("Enter domain name: ").strip().lower()

    if not domain:
        print("Domain cannot be empty.")
        return

    addresses = get_ip_addresses(domain)

    display_results(domain, addresses)


if __name__ == "__main__":
    main()
