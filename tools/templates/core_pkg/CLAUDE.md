# Core package templates

**Path**: `/tools/templates/core_pkg` (in the pfSense source tree, this lands at `/tools/templates/core_pkg` on the appliance when the dir is under `src/`).

**Upstream**: https://github.com/pfsense/pfsense/tree/master/tools/templates/core_pkg

**Netgate docs**: https://docs.netgate.com/pfsense/en/latest/packages/index.html

## Purpose

Per-core-package templates: each subdirectory (`base/`, `boot/`, `kernel/`, `kernel-debug/`, `kernel-symbols/`, `u-boot/`, `default-config/`, `default-config-serial/`, `_license/`) becomes a core pkg in the pfSense pkg repo.

## Inventory

- Subdirectories: `_license/`, `base/`, `boot/`, `default-config/`, `default-config-serial/`, `kernel/`, `kernel-debug/`, `kernel-symbols/`, `u-boot/`

---

*Auto-generated for N-MultiCloud's pfSense fork. Regenerate with the script in this fork's commit history if the upstream tree changes.*
