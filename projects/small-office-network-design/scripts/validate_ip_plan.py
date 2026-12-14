#!/usr/bin/env python3
"""Validate the private IPv4 subnets in the small-office lab."""
import ipaddress

VLAN_NETWORKS = {
    10: "192.168.10.0/24",
    20: "192.168.20.0/24",
    30: "192.168.30.0/24",
    40: "192.168.40.0/24",
}

def main():
    networks = {vlan: ipaddress.ip_network(cidr) for vlan, cidr in VLAN_NETWORKS.items()}
    ok = True

    for vlan, network in networks.items():
        gateway = network.network_address + 1
        if not network.is_private or gateway not in network:
            print(f"FAIL: VLAN {vlan}: {network}, gateway {gateway}")
            ok = False
        else:
            print(f"OK: VLAN {vlan}: {network}, gateway {gateway}")

    vlans = list(networks)
    for i, vlan_a in enumerate(vlans):
        for vlan_b in vlans[i + 1:]:
            if networks[vlan_a].overlaps(networks[vlan_b]):
                print(f"FAIL: VLAN {vlan_a} overlaps VLAN {vlan_b}")
                ok = False

    if ok:
        print("IP plan validation passed.")
    raise SystemExit(0 if ok else 1)

if __name__ == "__main__":
    main()
