# Small Office Network Design with VLAN Segmentation

**Status:** Proposed lab and configuration template. This project has not yet been verified in Packet Tracer or on physical equipment. Add your own screenshots and actual test results after implementation.

## Objective
Design a small office network that separates departments into VLANs, provides inter-VLAN routing and DHCP, and restricts guest access to internal private networks.

## Logical topology

```mermaid
flowchart TB
  R["R1 - Router-on-a-stick\nGateways, DHCP and guest ACL"]
  SW["SW1 - Access switch\n802.1Q trunk"]
  A["Administration\nVLAN 10\n192.168.10.0/24"]
  F["Finance\nVLAN 20\n192.168.20.0/24"]
  I["IT\nVLAN 30\n192.168.30.0/24"]
  G["Guest\nVLAN 40\n192.168.40.0/24"]
  R --- SW
  SW --- A
  SW --- F
  SW --- I
  SW --- G
```

## VLAN and addressing plan

| VLAN | Name | Network | Gateway |
|---:|---|---|---|
| 10 | ADMIN | 192.168.10.0/24 | 192.168.10.1 |
| 20 | FINANCE | 192.168.20.0/24 | 192.168.20.1 |
| 30 | IT | 192.168.30.0/24 | 192.168.30.1 |
| 40 | GUEST | 192.168.40.0/24 | 192.168.40.1 |

## Lab requirements
- Cisco Packet Tracer or compatible Cisco IOS lab
- One router and one Layer 2 switch
- End devices assigned to each VLAN

## Build steps
1. Create the topology and connect router G0/0 to switch G0/1.
2. Apply the switch VLAN and trunk configuration in `configs/switch1.txt`.
3. Apply the router subinterface, DHCP and ACL configuration in `configs/router1.txt`.
4. Set end devices to obtain addresses through DHCP.
5. Follow the [verification plan](docs/verification.md).
6. Save screenshots and actual outputs in the `evidence/` folder.

Interface names may vary by Packet Tracer device model; adapt them consistently.

## Security notes
The sample guest ACL denies access to RFC1918 private address ranges and permits other IP traffic. It is a basic learning example, not a complete production firewall policy. Internet access/NAT is not configured in this starter lab.

## Evidence to add
- Packet Tracer topology screenshot
- VLAN and trunk status
- Router interface and routing output
- DHCP lease evidence for each VLAN
- Guest-to-internal access test results

Do not invent successful results. Record only tests you personally perform. Never commit employer network details, credentials, VPN keys or customer information.

## Learning outcomes
VLAN segmentation, 802.1Q trunking, router-on-a-stick, DHCP scopes, ACL behaviour and basic network troubleshooting.
