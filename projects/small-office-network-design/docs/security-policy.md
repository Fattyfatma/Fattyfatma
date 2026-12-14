# Lab Security Policy

## Intended behaviour
- Departmental endpoints are separated into individual VLANs.
- Router-on-a-stick provides Layer 3 connectivity.
- Guest VLAN traffic is denied to RFC1918 private IPv4 ranges.
- The example ACL permits other guest IP traffic.

## Limitations
This is a learning lab, not a production-ready security design. The ACL is stateless and does not provide application-aware inspection, authentication, endpoint protection, wireless security, centralized logging or a dedicated firewall. Internet access and NAT are not configured in the starter configuration.

## Safe handling
Use fictional lab addresses and credentials. Never commit real VPN keys, passwords, public endpoints, customer data or confidential employer configurations.
