
from urllib.parse import urlparse
import ipaddress
import socket

def validate_target(url):
    parsed = urlparse(url)

    if parsed.scheme != "https":
        raise ValueError("HTTPS targets are required.")

    if not parsed.hostname:
        raise ValueError("Invalid target hostname.")

    if parsed.username or parsed.password:
        raise ValueError("Credentials in URLs are not accepted.")

    if parsed.port not in (None, 443):
        raise ValueError("Only standard HTTPS port 443 is supported.")

    hostname = parsed.hostname

    if hostname == "localhost":
        raise ValueError("Local targets are not supported.")

    try:
        addresses = socket.getaddrinfo(
            hostname, 443, type=socket.SOCK_STREAM
        )
    except socket.gaierror:
        raise ValueError("Unable to resolve target hostname.")

    for address in addresses:
        ip = ipaddress.ip_address(address[4][0])

        if not ip.is_global:
            raise ValueError("Private or reserved addresses are blocked.")

    return f"https://{hostname}{parsed.path or '/'}"
