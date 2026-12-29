"""
Create a list of in-scope subnets/IPs based on a CIDR range that excludes any
IPs/subnets that are out of scope.

The exclusions file has one IP or CIDR per line; '#' starts a comment.
If any line is invalid, the script exits with an error and writes nothing.
"""

import sys
from ipaddress import collapse_addresses, ip_network


def read_exclusions(path):
    exclusions = []
    with open(path, encoding="utf-8-sig") as f:
        for line_number, line in enumerate(f, 1):
            entry = line.split("#")[0].strip()
            if not entry:
                continue
            try:
                exclusions.append(ip_network(entry))
            except ValueError as e:
                sys.exit(f"Error: {path} line {line_number}: {e}")
    return exclusions


def exclude(networks, excluded):
    """Return networks with the excluded subnet removed."""
    remaining = []
    for network in networks:
        if not network.overlaps(excluded):
            remaining.append(network)
        elif not network.subnet_of(excluded):
            # Partly excluded: keep the pieces around the excluded subnet
            remaining.extend(network.address_exclude(excluded))
        # Otherwise it is fully excluded, so drop it
    return remaining


def main():
    if len(sys.argv) != 4:
        sys.exit("Usage: python narrow_subnets.py <CIDR_RANGE> <SUBNETS_FILE> <OUTPUT_FILE>")

    cidr_range, subnets_file, output_file = sys.argv[1:]

    try:
        main_range = ip_network(cidr_range)
    except ValueError as e:
        sys.exit(f"Error: {e}")

    in_scope = [main_range]
    for excluded in read_exclusions(subnets_file):
        if not excluded.overlaps(main_range):
            print(f"Warning: {excluded} is outside {main_range}", file=sys.stderr)
        in_scope = exclude(in_scope, excluded)

    with open(output_file, "w") as f:
        for network in collapse_addresses(in_scope):
            f.write(f"{network}\n")

    print(f"Filtered ranges saved to {output_file}")


if __name__ == "__main__":
    main()