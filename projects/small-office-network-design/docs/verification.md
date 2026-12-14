# Verification Plan

Run these checks after implementing the lab. Record the actual results; do not mark tests as passed before performing them.

## Switch checks
```text
show vlan brief
show interfaces trunk
show interfaces status
```
Confirm VLANs 10, 20, 30 and 40 exist, access ports are assigned correctly, and the router uplink trunks the required VLANs.

## Router checks
```text
show ip interface brief
show ip route
show ip dhcp binding
show access-lists
```
Confirm router subinterfaces are up/up, connected routes exist, DHCP leases are issued, and guest ACL counters increment during tests.

## Client checks
1. Set one test PC in each VLAN to DHCP.
2. Confirm the assigned subnet and default gateway.
3. Ping the local gateway.
4. Test same-VLAN connectivity.
5. Test inter-VLAN connectivity according to your intended policy.
6. From a guest client, test access to hosts in internal VLANs; the sample ACL should block RFC1918 destinations.

## Results log

| Test | Expected result | Actual result |
|---|---|---|
| Admin DHCP | Address in 192.168.10.0/24 | To be recorded |
| Finance DHCP | Address in 192.168.20.0/24 | To be recorded |
| IT DHCP | Address in 192.168.30.0/24 | To be recorded |
| Guest DHCP | Address in 192.168.40.0/24 | To be recorded |
| Guest to internal subnets | Blocked | To be recorded |
| Trunk VLANs 10,20,30,40 | Present | To be recorded |

Add Packet Tracer version, device models, date and screenshots when complete.
