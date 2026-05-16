# Filesystem providers

**Path**: `/src/usr/local/pfSense/include/Services/Filesystem/Provider` (in the pfSense source tree, this lands at `/src/usr/local/pfSense/include/Services/Filesystem/Provider` on the appliance when the dir is under `src/`).

**Upstream**: https://github.com/pfsense/pfsense/tree/master/src/usr/local/pfSense/include/Services/Filesystem/Provider

## Purpose

Concrete filesystem providers (one class per backing FS such as UFS or ZFS). They expose dataset/snapshot/usage operations to the service layer.

## Inventory

- Files: `AbstractProvider.php`, `SystemProvider.php` (2 files)

---

*Auto-generated for N-MultiCloud's pfSense fork. Regenerate with the script in this fork's commit history if the upstream tree changes.*
