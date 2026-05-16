# pfSense port overrides

**Path**: `/tools/conf/pfPorts` (in the pfSense source tree, this lands at `/tools/conf/pfPorts` on the appliance when the dir is under `src/`).

**Upstream**: https://github.com/pfsense/pfsense/tree/master/tools/conf/pfPorts

**Netgate docs**: https://docs.netgate.com/pfsense/en/latest/packages/index.html

## Purpose

Per-port configuration overrides for FreeBSD ports that pfSense builds with custom options — Makefile fragments, patches, OPTIONS settings, and metadata for the packages that ship in the pfSense image.

## Inventory

- Files: `make.conf`, `poudriere_bulk`, `poudriere_bulk.exclude.arm.armv7` (3 files)

---

*Auto-generated for N-MultiCloud's pfSense fork. Regenerate with the script in this fork's commit history if the upstream tree changes.*
