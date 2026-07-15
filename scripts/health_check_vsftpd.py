#!/usr/bin/env python3
"""Sonde le service vsftpd. Exit 0 si OK, 2 sinon."""
import socket
import sys

HOST = "10.0.0.208"
PORT = 21
TIMEOUT = 5


def main() -> int:
    try:
        with socket.create_connection((HOST, PORT), timeout=TIMEOUT) as s:
            banner = s.recv(128).decode(errors="ignore")
    except OSError as exc:
        print(f"vsftpd: KO ({exc})", file=sys.stderr)
        return 2
    if "FTP" not in banner.upper():
        print(f"vsftpd: banniere inattendue ({banner!r})", file=sys.stderr)
        return 2
    print("vsftpd: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
