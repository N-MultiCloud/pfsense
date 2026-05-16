# Admin binaries

**Path**: `/src/usr/local/sbin` (in the pfSense source tree, this lands at `/src/usr/local/sbin` on the appliance when the dir is under `src/`).

**Upstream**: https://github.com/pfsense/pfsense/tree/master/src/usr/local/sbin

## Purpose

Privileged CLI tools shipped at `/usr/local/sbin`. Includes pfSense-specific admin scripts and helpers invoked by the webConfigurator and `rc.*` scripts.

## Inventory

- Files: `acbupload.php`, `athctrl.sh`, `cleargmirror.sh`, `cleargpt.sh`, `execacb.php`, `gmirror_status_check.php`, `kmemusage.sh`, `mpd.script`, `openvpn.attributes.sh`, `openvpn.connect_async.sh`, `openvpn.learn-address.sh`, `openvpn_connect_async.php`, `ovpn-dnslinkup`, `ovpn-linkdown`, `ovpn-linkup` …

---

*Auto-generated for N-MultiCloud's pfSense fork. Regenerate with the script in this fork's commit history if the upstream tree changes.*
