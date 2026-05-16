# PHP backend library (heart of pfSense)

**Path**: `/src/etc/inc` (in the pfSense source tree, this lands at `/src/etc/inc` on the appliance when the dir is under `src/`).

**Upstream**: https://github.com/pfsense/pfsense/tree/master/src/etc/inc

**Netgate docs**: https://docs.netgate.com/pfsense/en/latest/config/index.html

## Purpose

The core PHP library of pfSense — every subsystem has a `*.inc` file here (e.g. `filter.inc`, `interfaces.inc`, `vpn.inc`, `system.inc`, `config.inc`, `auth.inc`, `pkg-utils.inc`). The web UI under `src/usr/local/www/` and the `rc.*` scripts under `src/etc/` include these files to read/write `config.xml`, render firewall rules, manage services, and apply OS-level settings. **This is where most non-UI feature logic lives.**

## Inventory

- Subdirectories: `priv/`
- Files: `acb.inc`, `auth.inc`, `auth_check.inc`, `auth_func.inc`, `authgui.inc`, `captiveportal.inc`, `certs.inc`, `config.console.inc`, `config.gui.inc`, `config.inc`, `config.lib.inc`, `copyget.inc`, `copynotice.inc`, `crypt.inc`, `dyndns.class` …

---

*Auto-generated for N-MultiCloud's pfSense fork. Regenerate with the script in this fork's commit history if the upstream tree changes.*
