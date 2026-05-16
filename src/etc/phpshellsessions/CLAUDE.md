# PHP shell sessions (`pfSsh.php`)

**Path**: `/src/etc/phpshellsessions` (in the pfSense source tree, this lands at `/src/etc/phpshellsessions` on the appliance when the dir is under `src/`).

**Upstream**: https://github.com/pfsense/pfsense/tree/master/src/etc/phpshellsessions

**Netgate docs**: https://docs.netgate.com/pfsense/en/latest/development/executing-php-from-the-command-line.html

## Purpose

Scriptable sessions for `pfSsh.php` — pfSense's interactive PHP shell. Each file is a recipe that automates a maintenance task (reset to factory, gather support data, etc.).

## Inventory

- Files: `changepassword`, `cryptconfig`, `disablecarp`, `disablecarpmaint`, `disabledhcpd`, `disablereferercheck`, `enableallowallwan`, `enablecarp`, `enablecarpmaint`, `enablesshd`, `externalconfiglocator`, `gatewaystatus`, `generateguicert`, `gitsync`, `installpkg` …

---

*Auto-generated for N-MultiCloud's pfSense fork. Regenerate with the script in this fork's commit history if the upstream tree changes.*
