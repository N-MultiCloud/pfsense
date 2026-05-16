# Build & dev tools

**Path**: `/tools` (in the pfSense source tree, this lands at `/tools` on the appliance when the dir is under `src/`).

**Upstream**: https://github.com/pfsense/pfsense/tree/master/tools

**Netgate docs**: https://docs.netgate.com/pfsense/en/latest/development/development-environment/index.html

## Purpose

Out-of-tree build, packaging, and developer tooling. Not shipped to the appliance — used by `build.sh` and the Netgate release pipeline.

## Inventory

- Subdirectories: `conf/`, `installer/`, `rector/`, `scripts/`, `templates/`
- Files: `build_snapshots.sh`, `builder_common.sh`, `builder_defaults.sh` (3 files)

---

*Auto-generated for N-MultiCloud's pfSense fork. Regenerate with the script in this fork's commit history if the upstream tree changes.*
