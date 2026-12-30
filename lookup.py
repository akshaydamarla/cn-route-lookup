"""Explain one IPv4 forwarding decision using a local routing table."""
from ipaddress import IPv4Address, IPv4Network
from typing import NamedTuple
import argparse
import csv


class Route(NamedTuple):
    prefix: IPv4Network
    interface: str
    metric: int


def load_table(stream):
    routes = []
    for row in csv.DictReader(stream):
        route = Route(IPv4Network(row["prefix"]), row["interface"], int(row["metric"]))
        if not route.interface or route.metric < 0:
            raise ValueError(f"invalid route {row}")
        routes.append(route)
    return routes


def candidates(routes, address):
    ip = IPv4Address(address)
    matches = [r for r in routes if ip in r.prefix]
    # Stable sort keeps file order when prefix length and metric both tie.
    return sorted(matches, key=lambda r: (-r.prefix.prefixlen, r.metric))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("table", type=argparse.FileType("r"))
    cli.add_argument("addresses", nargs="+")
    args = cli.parse_args()
    try:
        routes = load_table(args.table)
        for address in args.addresses:
            matches = candidates(routes, address)
            print(address, "->", matches[0].interface if matches else "unreachable")
            for i, route in enumerate(matches):
                label = "selected" if i == 0 else "skipped "
                print(f"  {label} {str(route.prefix):18} {route.interface:12} metric {route.metric}")
    except (KeyError, TypeError, ValueError) as e:
        cli.error(str(e))
