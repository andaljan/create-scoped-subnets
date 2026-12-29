Given a network CIDR and a list of IPs/subnets to exclude, this script generates a list of the subnets that remain in scope. It's handy when a client can only give you their overall range and a list of exclusions.

### Usage
You will need:
- A CIDR range e.g. `1.2.3.4/16`
- A line-delimited text file containing IPs and or CIDRs to exclude e.g. `exclude.txt`
1. Clone repo
2. Run `python3 create-subnet-scope.py <CIDR range> <exclude.txt> <ips-within-scope.txt>`
