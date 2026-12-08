---
tags: [note, shell, command-line, linux, tool]
qa:
 - What to do when libx11 fails, or is not found by a snapd installation? Reinstall the host libraries and snapd (sudo apt --reinstall install libx11-6 snapd), then refresh the affected snaps and check the snapd status and logs.
 - When should a broken snap be repaired by reinstalling its host dependencies rather than the snap itself, and how do you tell the two failure modes apart?
---

# snap

> **Snap** is Canonical's package format and deployment system for Linux: a snap is a self-contained SquashFS image carrying the application, its libraries and declarative metadata, and `snapd` is the daemon that installs it, mounts it, mediates its access to the host and refreshes it in the background. The format is distribution-independent and the package is not built against the host's library versions — which is what lets the same snap run across distributions, and what makes the sandbox and the host integration the interesting part.

## In the toolchain

| | |
| --- | --- |
| **Abstract task** | Package management |
| **Relation** | `apt` / `flatpak` |
| **Main advantage** | Sandboxed, cross-distribution application delivery |

## Typical use

```sh
snap find ripgrep
sudo snap install ripgrep
snap list
snap info ripgrep
sudo snap refresh
sudo snap revert ripgrep
```

## Concepts

| Term | What it is |
| --- | --- |
| **snapd** | The system daemon and client that install, remove, refresh and revert snaps. |
| **snap** | A compressed SquashFS image containing the application, its bundled dependencies and metadata. |
| **Snap Store** | Canonical's publishing and distribution service for snaps. |
| **Channel** | A `track/risk` pair (`latest/stable`, `2.0/stable`, `latest/edge`) selecting a release line and its stability. |
| **Revision** | An immutable build of a snap; refreshing moves to a new revision and `snap revert` returns to the previous one. |
| **Confinement** | The sandbox mode: `strict` (mediated access through interfaces), `classic` (full host access) or `devmode` (unconfined, for development). |
| **Interface** | A mediated permission between a snap (plug) and the system or another snap (slot) — audio, network, home, removable media, content sharing. |
| **Base snap** | The minimal runtime filesystem a snap is built against and mounts at run time. |
| **Snapcraft** | The build tool that turns a project into a snap, usually inside a Multipass VM. |

## How it reads

Snap is **application delivery**, not a replacement for the distribution's package manager. `apt` and `dnf` own the system: the kernel, the service stack, the libraries the distribution ships and the packages that must integrate with it. Snap packages an application with its own runtime so it can be installed on any supported distribution without rebuilding for that distribution's library versions. The two coexist; a host that uses snap for browsers and IDEs still uses `apt` for the base system.

The trade is explicit. Bundling buys distribution independence and atomic, revertible updates; it costs disk space and startup time, because the SquashFS is mounted and decompressed on demand. Automatic background refreshes keep applications current and are also the most common objection: the schedule can be configured or paused, but the default is unattended change.

Confinement is the security story and its weak point at once. The sandbox relies heavily on AppArmor; where another major Linux Security Module such as SELinux is active, the snap sandbox is degraded. Interfaces are the mechanism that makes a confined application usable — without the right plug and slot, a desktop app cannot see the camera, the microphone or the user's files — and the interface set is the practical limit on what a snap can do.

Snap requires systemd, which makes it at home on Ubuntu, Debian, Fedora and most modern distributions but not on systems that cannot adopt that init. Ubuntu and its official derivatives ship it by default; other distributions and derivative projects have variously adopted, complemented or removed it.

## Read it with

- [apt](/view.html?p=notes/technica/general/apt.md) — the Debian-family system package manager snap sits beside.
- [dnf](/view.html?p=notes/technica/general/dnf.md) — the RPM-family counterpart.
- [brew](/view.html?p=notes/technica/general/brew.md) — the user-space package manager with a similar cross-platform ambition.
- [AppImage](/view.html?p=notes/technica/general/appimage.md) — the other self-contained Linux application format.

## References

- [Snap (software)](https://en.wikipedia.org/wiki/Snap_(software))
- [Snapcraft](https://snapcraft.io/)
- [Snapcraft documentation](https://snapcraft.io/docs)
- [snapd](https://github.com/canonical/snapd)
