# Build scripts

**Path**: `/build/scripts` (in the pfSense source tree, this lands at `/build/scripts` on the appliance when the dir is under `src/`).

**Upstream**: https://github.com/pfsense/pfsense/tree/master/build/scripts

**Netgate docs**: https://docs.netgate.com/pfsense/en/latest/development/development-environment/index.html

## Purpose

Shell/Python helpers invoked by `build.sh` and the FreeBSD release tooling. Includes package builders, image assemblers, and CI glue. Do not run by hand outside the FreeBSD build environment.

## Inventory

- Files: `build_freebsd.sh`, `common.subr`, `create_core_pkg.sh`, `git_checkout.sh`, `install_freebsd.sh` (5 files)

---

*Auto-generated for N-MultiCloud's pfSense fork. Regenerate with the script in this fork's commit history if the upstream tree changes.*
