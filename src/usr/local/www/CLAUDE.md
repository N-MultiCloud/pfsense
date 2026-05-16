# webConfigurator (PHP web UI)

**Path**: `/src/usr/local/www` (in the pfSense source tree, this lands at `/src/usr/local/www` on the appliance when the dir is under `src/`).

**Upstream**: https://github.com/pfsense/pfsense/tree/master/src/usr/local/www

**Netgate docs**: https://docs.netgate.com/pfsense/en/latest/config/general-setup.html

## Purpose

The full pfSense web UI — every URL on the webConfigurator maps to a `*.php` file here. UI pages include `*.inc` files from `src/etc/inc/` to do real work. Static assets live in `css/`, `js/`, `vendor/`; reusable form widgets in `classes/Form/`; dashboard widgets in `widgets/`; setup wizards in `wizards/`. When adding a feature, you typically (1) add or extend an `*.inc` function and (2) add or extend a corresponding `*.php` page here.

## Inventory

- Subdirectories: `apple-touch/`, `classes/`, `csrf/`, `css/`, `includes/`, `js/`, `shortcuts/`, `vendor/`, `widgets/`, `wizards/`
- Files: `404.html`, `50x.html`, `android-chrome-192x192.png`, `android-chrome-512x512.png`, `bandwidth_by_ip.php`, `browserconfig.xml`, `crash_reporter.php`, `csrf_error.php`, `diag_arp.php`, `diag_authentication.php`, `diag_backup.php`, `diag_command.php`, `diag_confbak.php`, `diag_defaults.php`, `diag_dns.php` …

---

*Auto-generated for N-MultiCloud's pfSense fork. Regenerate with the script in this fork's commit history if the upstream tree changes.*
