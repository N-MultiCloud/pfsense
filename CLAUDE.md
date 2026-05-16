# pfSense (fork)

**Path**: `/` (in the pfSense source tree, this lands at `/` on the appliance when the dir is under `src/`).

**Upstream**: https://github.com/pfsense/pfsense

## Purpose

Main repository for pfSense — a FreeBSD-based open-source network firewall distribution maintained by Netgate. This fork lives under `nmulticloud-context/pfsense/` for N-MultiCloud reference and comparison work against the OPNsense fork at `../opnsense/`. Upstream is `https://github.com/pfsense/pfsense` (default branch `master`). Build system is a `make`/`build.sh` driven FreeBSD image builder; the shipped product is a PHP web UI plus a large library of PHP infrastructure scripts that wrap FreeBSD subsystems (pf, dnsmasq, unbound, kea, strongswan, openvpn, frr, …).

## Inventory

- Subdirectories: `build/`, `src/`, `tests/`, `tools/`
- Files: `BOOTSTRAP.md`, `LICENSE`, `README.md`, `build.conf.sample`, `build.sh`, `composer.json`, `composer.lock`, `rector.php`, `zanata.xml` (9 files)

---

*Auto-generated for N-MultiCloud's pfSense fork. Regenerate with the script in this fork's commit history if the upstream tree changes.*
