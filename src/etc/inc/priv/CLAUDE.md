# Privilege definitions

**Path**: `/src/etc/inc/priv` (in the pfSense source tree, this lands at `/src/etc/inc/priv` on the appliance when the dir is under `src/`).

**Upstream**: https://github.com/pfsense/pfsense/tree/master/src/etc/inc/priv

**Netgate docs**: https://docs.netgate.com/pfsense/en/latest/usermanager/user-management-and-authentication.html

## Purpose

Per-page privilege definitions used by pfSense RBAC. Each `*.priv.inc` file declares the permissions a webConfigurator page requires; these feed the user/group privilege editor.

## Inventory

- Files: `user.priv.inc` (1 files)

---

*Auto-generated for N-MultiCloud's pfSense fork. Regenerate with the script in this fork's commit history if the upstream tree changes.*
