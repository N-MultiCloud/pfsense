# Image rootfs

**Path**: `/src` (in the pfSense source tree, this lands at `/src` on the appliance when the dir is under `src/`).

**Upstream**: https://github.com/pfsense/pfsense/tree/master/src

## Purpose

Files staged into the pfSense image filesystem root. Mirrors the target FreeBSD layout — anything under `src/` lands at the same absolute path on the appliance (`src/etc/…` → `/etc/…`, `src/usr/local/www/…` → `/usr/local/www/…`). All runtime PHP, scripts, configs, and assets live here.

## Inventory

- Subdirectories: `etc/`, `usr/`

---

*Auto-generated for N-MultiCloud's pfSense fork. Regenerate with the script in this fork's commit history if the upstream tree changes.*
