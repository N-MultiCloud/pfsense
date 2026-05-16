# Widget definitions

**Path**: `/src/usr/local/www/widgets/widgets` (in the pfSense source tree, this lands at `/src/usr/local/www/widgets/widgets` on the appliance when the dir is under `src/`).

**Upstream**: https://github.com/pfsense/pfsense/tree/master/src/usr/local/www/widgets/widgets

**Netgate docs**: https://docs.netgate.com/pfsense/en/latest/monitoring/dashboard.html

## Purpose

The actual widget definitions — one PHP file per dashboard widget. To add a new dashboard widget you add a file here plus matching include/JS under the sibling directories.

## Inventory

- Files: `captive_portal_status.widget.php`, `carp_status.widget.php`, `disks.widget.php`, `dyn_dns_status.widget.php`, `gateways.widget.php`, `gmirror_status.widget.php`, `installed_packages.widget.php`, `interface_statistics.widget.php`, `interfaces.widget.php`, `ipsec.widget.php`, `log.widget.php`, `netgate_services_and_support.widget.php`, `ntp_status.widget.php`, `openvpn.widget.php`, `picture.widget.php` …

---

*Auto-generated for N-MultiCloud's pfSense fork. Regenerate with the script in this fork's commit history if the upstream tree changes.*
