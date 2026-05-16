# Setup wizards

**Path**: `/src/usr/local/www/wizards` (in the pfSense source tree, this lands at `/src/usr/local/www/wizards` on the appliance when the dir is under `src/`).

**Upstream**: https://github.com/pfsense/pfsense/tree/master/src/usr/local/www/wizards

**Netgate docs**: https://docs.netgate.com/pfsense/en/latest/config/setup-wizard.html

## Purpose

XML/PHP setup wizards (e.g. the initial Setup Wizard, OpenVPN wizard). The XML files describe the wizard steps and pfSense renders them via the wizard runner under `www/`.

## Inventory

- Files: `openvpn_wizard.inc`, `openvpn_wizard.xml`, `setup_wizard.xml`, `traffic_shaper_wizard_dedicated.inc`, `traffic_shaper_wizard_dedicated.xml`, `traffic_shaper_wizard_multi_all.inc`, `traffic_shaper_wizard_multi_all.xml` (7 files)

---

*Auto-generated for N-MultiCloud's pfSense fork. Regenerate with the script in this fork's commit history if the upstream tree changes.*
