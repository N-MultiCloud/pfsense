# Filesystem service

**Path**: `/src/usr/local/pfSense/include/Services/Filesystem` (in the pfSense source tree, this lands at `/src/usr/local/pfSense/include/Services/Filesystem` on the appliance when the dir is under `src/`).

**Upstream**: https://github.com/pfsense/pfsense/tree/master/src/usr/local/pfSense/include/Services/Filesystem

## Purpose

Filesystem abstraction — used by parts of the UI that need a pluggable view of disk/dataset state (UFS vs. ZFS, etc.).

## Inventory

- Subdirectories: `Provider/`
- Files: `Filesystem.php`, `Filesystems.php` (2 files)

---

*Auto-generated for N-MultiCloud's pfSense fork. Regenerate with the script in this fork's commit history if the upstream tree changes.*
