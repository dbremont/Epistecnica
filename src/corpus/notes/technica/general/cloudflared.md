---
tags: [note]
---

# Cloudflared

> An overlay network client that establishes outbound, encrypted control and data channels to Cloudflare’s edge, enabling private services to be exposed without inbound firewall openings.

> Cloudflared is not a tunnel - well yes (it's  a overlay - outbound connection enabler tool) - but it also offerts tunelling.

## Characterization

**Cloudflared is not the tunnel itself.**
It is the **daemon/client** that:

1. Initiates an outbound connection (typically over QUIC or HTTPS) to Cloudflare’s global edge.
2. Authenticates the origin service.
3. Registers a routing rule (hostname → local service).
4. Maintains persistent multiplexed connections.
5. Forwards traffic between the edge and the local origin.

The actual “tunnel” is the **logical connectivity fabric** formed between:

* The Cloudflare edge network, and
* One or more running cloudflared instances associated with a Tunnel ID.

## How's Tos

> `cloudflared tunnel --url http://localhost:8000`

## Architectural Model

### Control Plane

* Tunnel creation (UUID)
* Credential issuance
* Route binding (e.g., `app.example.com → localhost:8080`)
* Managed via Cloudflare Zero Trust / API

### Data Plane

* Outbound encrypted sessions from cloudflared to Cloudflare edge
* Edge receives public traffic
* Traffic is multiplexed over persistent connections
* Forwarded to local service via TCP/HTTP proxying

## Why It Is Not a “Tunnel” in the Classical Sense?

In classical networking:

* A tunnel = encapsulation of packets within another protocol (e.g., GRE, IPSec, VXLAN).
* Typically bidirectional and network-layer oriented.

Cloudflared:

* Operates primarily at L7 (HTTP) or L4 proxy level.
* Does not create a virtual network interface by default.
* Does not expose a routed subnet.
* Does not require inbound NAT/firewall rules.

Thus, more accurately:

> It is an outbound reverse-proxy agent participating in an overlay connectivity system.

## QA

### How do I run a private Cloudflare Tunnel?

> Run the connector with the tunnel token:

```sh
cloudflared tunnel run --token YOUR_TUNNEL_TOKEN
```

The token carries the tunnel UUID and credentials, so no local `credentials-file`/`config.yml` is needed; the tunnel is created and routed in the Cloudflare Zero Trust dashboard first.

This runs in the **foreground** — it is useful for testing and exits when the shell closes. For an always-on tunnel, install it as a systemd service (next QA).

### How do I run a Cloudflare Tunnel using systemd?

> The built-in installer creates and starts the service for you:

```sh
sudo cloudflared service install YOUR_TUNNEL_TOKEN
```

It writes the `cloudflared` systemd unit and starts it; manage it with `systemctl status cloudflared` and `journalctl -u cloudflared -f`. The installer is a wrapper around the same token-based `cloudflared tunnel run --token` command.

For a hand-written unit, create one yourself:

```sh
sudo nano /etc/systemd/system/cloudflared.service
```

```ini
[Unit]
Description=Cloudflare Tunnel
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
ExecStart=/usr/local/bin/cloudflared tunnel run --token YOUR_TUNNEL_TOKEN
Restart=on-failure
RestartSec=5

[Install]
WantedBy=multi-user.target
```

Then enable and start it:

```sh
sudo systemctl daemon-reload
sudo systemctl enable --now cloudflared
systemctl status cloudflared
journalctl -u cloudflared -f
```

Adjust the `cloudflared` binary path to your install (e.g. `/usr/bin/cloudflared`).

## References

- [Cloudflare Tunnel](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/)
