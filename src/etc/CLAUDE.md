# System /etc

**Path**: `/src/etc` (in the pfSense source tree, this lands at `/src/etc` on the appliance when the dir is under `src/`).

**Upstream**: https://github.com/pfsense/pfsense/tree/master/src/etc

**Netgate docs**: https://docs.netgate.com/pfsense/en/latest/config/index.html

## Purpose

System configuration files, init scripts (`rc.*`), and PHP includes shipped at `/etc` on the appliance. Most runtime behavior is driven from the `rc.*` scripts here in tandem with `inc/` library code.

## Inventory

- Subdirectories: `inc/`, `phpshellsessions/`, `skel/`
- Files: `bogons`, `bogonsv6`, `dh-parameters.1024`, `dh-parameters.2048`, `dh-parameters.3072`, `dh-parameters.4096`, `dh-parameters.6144`, `dh-parameters.8192`, `host.conf`, `pfSense-ddb.conf`, `pfSense-devd.conf`, `pfSense-rc`, `pfSense-rc.shutdown`, `pfSense.obsoletedfiles`, `rc.backup_aliastables.sh` …

---

*Auto-generated for N-MultiCloud's pfSense fork. Regenerate with the script in this fork's commit history if the upstream tree changes.*
