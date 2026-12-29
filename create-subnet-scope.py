'''
Create a list of in-scope subnets/IPs based on a CIDR range that exclude any IPs/subnets that are out of scope.
'''

import sys
from netaddr import IPSet, IPNetwork

def narrow_cidr_range(cidr_range, subnets_file, output_file):
    try:
        # Initialize the main range as an IPSet
        main_range = IPSet([cidr_range])
        
        # Read subnets from the file
        with open(subnets_file, 'r') as f:
            subnets = [line.strip() for line in f if line.strip()]
        
        # Remove excluded subnets from the main range
        for subnet in subnets:
            try:
                main_range.remove(subnet)
            except ValueError:
                print(f"Invalid subnet ignored: {subnet}")
        
        # Write the remaining ranges to the output file
        with open(output_file, 'w') as f:
            for subnet in main_range.iter_cidrs():
                f.write(f"{subnet}\n")
        
        print(f"Filtered ranges saved to {output_file}")
    
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python narrow_subnets.py <CIDR_RANGE> <SUBNETS_FILE> <OUTPUT_FILE>")
        sys.exit(1)
    
    cidr_range = sys.argv[1]
    subnets_file = sys.argv[2]
    output_file = sys.argv[3]
    
    narrow_cidr_range(cidr_range, subnets_file, output_file)
