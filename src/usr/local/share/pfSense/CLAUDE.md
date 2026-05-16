# pfSense-specific shared data

**Path**: `/src/usr/local/share/pfSense` (in the pfSense source tree, this lands at `/src/usr/local/share/pfSense` on the appliance when the dir is under `src/`).

**Upstream**: https://github.com/pfsense/pfsense/tree/master/src/usr/local/share/pfSense

## Purpose

Read-only shared data scoped to pfSense — ASCII-art splash, trusted signing keys for pkg, RADIUS dictionaries, default SSL material, etc.

## Inventory

- Subdirectories: `ascii-art/`, `keys/`, `radius/`, `ssl/`
- Files: `fix_for_SA-19-10.ufs`, `iso_3166-1_list_en.xml` (2 files)

---

*Auto-generated for N-MultiCloud's pfSense fork. Regenerate with the script in this fork's commit history if the upstream tree changes.*
