# Common protocol concepts
| Protocol | Common purpose | Typical destination port |
| --- | --- | --- |
| DNS | Resolve names; commonly UDP, also TCP | 53 |
| HTTP | Web communication | 80 |
| HTTPS | HTTP over a protected transport | 443 |
| SSH | Secure remote access | 22 |
| SMTP | Mail transfer | 25 |
| IMAP | Mail access; TLS variant often 993 | 143 / 993 |

Ports are conventions, not proof of which service is running.

TCP provides a reliable ordered byte stream; it does not preserve application message boundaries. UDP sends datagrams without TCP's reliability guarantees.

A router selects a route based on destination network and forwarding information. A subnet mask describes the network portion of an address. DNS resolution and routing solve different problems.
