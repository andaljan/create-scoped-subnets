# Create Subnet Scope

Given a network CIDR and a list of IPs/subnets to exclude, this script generates a list of the subnets that remain in scope. It's handy when a client can only give you their overall range and a list of exclusions.

## Requirements

- Python 3.7+ (no other dependencies)
- A CIDR range, e.g. `10.0.0.0/16`
- A text file of IPs and/or CIDRs to exclude, one per line, e.g. `exclude.txt`

## Usage

1. Clone this repo.
2. Run the script:

   ```
   python3 create-subnet-scope.py <CIDR_RANGE> <EXCLUSIONS_FILE> <OUTPUT_FILE>
   ```

For example:

```
python3 create-subnet-scope.py 10.0.0.0/16 exclude.txt ips-within-scope.txt
```

## Notes

- CIDRs must start at the network address: `10.0.5.0/24`, not `10.0.5.7/24`.
- Dash ranges such as `10.0.0.1-10.0.0.50` aren't supported.
- Anything after a `#` in the exclusions file is treated as a comment.
- If any exclusion is invalid, the script exits with an error and writes nothing. An output file from an earlier run is left as it was, so check that the run succeeded before using it.
- The output file is overwritten on each successful run, so don't give it the same name as your exclusions file.
