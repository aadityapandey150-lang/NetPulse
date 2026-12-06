import socket

domain = input("Enter Domain name: ")
domain = domain.strip().lower()

def resolve_domain(domain):
    try:
        ip_address = socket.gethostbyname(domain)
        return ip_address

    except socket.gaierror:
        return None


if not domain:
    print("Domain name is Empty!! Please Enter Domain name")
else:
    print("Domain Recevied", domain)

if domain:
    result = resolve_domain(domain)

    if result:
        print("Domain Resolved successfully!")
        print("Ip Address:", result)
    else:
        print("Unable to Resolve Domain")


