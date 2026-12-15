# Computer networking practice — TutoCore

Practice IPv4 subnet calculations, routing fundamentals, protocol concepts and local client/server behavior. Examples use Python's standard library and do not scan networks.

## Start here

Run `python subnet_lab.py 192.0.2.17/28`, `python local_tcp_demo.py`, and `python -m unittest discover -s tests -v`. The TCP demo binds only to the loopback interface and uses an ephemeral local port.

## Practice path

| Resource | What to practice |
|---|---|
| [subnet_lab.py](subnet_lab.py) | IPv4 networks and masks |
| [local_tcp_demo.py](local_tcp_demo.py) | One local TCP connection |
| [protocols.md](protocols.md) | Ports, protocols and routing concepts |
| [exercises.md](exercises.md) | Subnet and troubleshooting reasoning |
| [tests/test_subnet.py](tests/test_subnet.py) | Example subnet checks |

## How to use this resource

Try each task before checking the example or solution. Change inputs, test boundaries, and explain the result in your own words.

Validation: Subnet calculations and local TCP demo tested with Python; no external traffic.

## Continue learning

- [TutoCore learning resource](https://www.tutocore.in/tutorials/basic-networking--the-complete-tutorial)
- [Authoritative reference](https://docs.python.org/3/library/ipaddress.html)

This educational resource is published by TutoCore. AI assistance was used to prepare the examples; validation details and limitations are stated above.
