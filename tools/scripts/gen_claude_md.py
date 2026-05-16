#!/usr/bin/env python3
"""Generate CLAUDE.md files for every directory in the pfSense fork.

Each CLAUDE.md is a short, navigation-focused note: what the directory is for,
the role it plays in pfSense, links to relevant upstream documentation, and
short file inventory hints. The notes are auto-generated so they can be
regenerated when the upstream tree changes.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

ROOT = Path("/home/emersonfelipesp/personal-context/nmulticloud-context/pfsense")
DOCS_BASE = "https://docs.netgate.com/pfsense/en/latest/"

# Path-prefix to (title, description, doc_url_suffix) mapping. First match wins.
# Tuples are matched against the relative path from ROOT, using POSIX
# separators. Longest prefix wins so ordering below is important.
PROFILES: list[tuple[str, str, str, str]] = [
    # ----- ROOT -----
    ("", "pfSense (fork)",
     "Main repository for pfSense — a FreeBSD-based open-source network "
     "firewall distribution maintained by Netgate. This fork lives under "
     "`nmulticloud-context/pfsense/` for N-MultiCloud reference and "
     "comparison work against the OPNsense fork at `../opnsense/`. Upstream "
     "is `https://github.com/pfsense/pfsense` (default branch `master`). "
     "Build system is a `make`/`build.sh` driven FreeBSD image builder; the "
     "shipped product is a PHP web UI plus a large library of PHP "
     "infrastructure scripts that wrap FreeBSD subsystems (pf, dnsmasq, "
     "unbound, kea, strongswan, openvpn, frr, …).",
     ""),

    # ----- BUILD -----
    ("build", "Build helpers",
     "pfSense build-system support files used by `build.sh` at the repo "
     "root. Contains installer extras and build scripts that assemble a "
     "FreeBSD-based pfSense image.",
     "development/development-environment/index.html"),
    ("build/installer-extras", "Installer extras",
     "Extra files copied into the pfSense installer image (boot loader "
     "tweaks, scripts the installer invokes). Touched only when the "
     "installer or boot media layout changes.",
     "install/index.html"),
    ("build/scripts", "Build scripts",
     "Shell/Python helpers invoked by `build.sh` and the FreeBSD release "
     "tooling. Includes package builders, image assemblers, and CI "
     "glue. Do not run by hand outside the FreeBSD build environment.",
     "development/development-environment/index.html"),

    # ----- SRC -----
    ("src", "Image rootfs",
     "Files staged into the pfSense image filesystem root. Mirrors the "
     "target FreeBSD layout — anything under `src/` lands at the same "
     "absolute path on the appliance (`src/etc/…` → `/etc/…`, "
     "`src/usr/local/www/…` → `/usr/local/www/…`). All runtime PHP, "
     "scripts, configs, and assets live here.",
     ""),

    # ----- /etc -----
    ("src/etc", "System /etc",
     "System configuration files, init scripts (`rc.*`), and PHP includes "
     "shipped at `/etc` on the appliance. Most runtime behavior is driven "
     "from the `rc.*` scripts here in tandem with `inc/` library code.",
     "config/index.html"),
    ("src/etc/inc", "PHP backend library (heart of pfSense)",
     "The core PHP library of pfSense — every subsystem has a `*.inc` file "
     "here (e.g. `filter.inc`, `interfaces.inc`, `vpn.inc`, `system.inc`, "
     "`config.inc`, `auth.inc`, `pkg-utils.inc`). The web UI under "
     "`src/usr/local/www/` and the `rc.*` scripts under `src/etc/` "
     "include these files to read/write `config.xml`, render firewall "
     "rules, manage services, and apply OS-level settings. **This is "
     "where most non-UI feature logic lives.**",
     "config/index.html"),
    ("src/etc/inc/priv", "Privilege definitions",
     "Per-page privilege definitions used by pfSense RBAC. Each "
     "`*.priv.inc` file declares the permissions a webConfigurator page "
     "requires; these feed the user/group privilege editor.",
     "usermanager/user-management-and-authentication.html"),
    ("src/etc/phpshellsessions", "PHP shell sessions (`pfSsh.php`)",
     "Scriptable sessions for `pfSsh.php` — pfSense's interactive PHP "
     "shell. Each file is a recipe that automates a maintenance task "
     "(reset to factory, gather support data, etc.).",
     "development/executing-php-from-the-command-line.html"),
    ("src/etc/skel", "Skeleton home files",
     "Default skeleton dotfiles copied into new user home directories on "
     "the appliance (`.profile`, shell aliases, etc.).",
     ""),

    # ----- /usr -----
    ("src/usr", "/usr tree",
     "Userland files installed under `/usr` on the appliance. In pfSense "
     "almost everything app-specific lives under `usr/local/`.",
     ""),
    ("src/usr/local", "/usr/local tree",
     "FreeBSD's conventional location for ports/packages and "
     "appliance-local software. Hosts the web UI (`www/`), pfSense "
     "Composer/PHP classes (`pfSense/`), CLI helpers (`bin/`, `sbin/`), "
     "captive portal assets, package configuration, locale files, and "
     "shared resources.",
     ""),
    ("src/usr/local/bin", "User binaries / scripts",
     "User-mode CLI helpers shipped under `/usr/local/bin`. Mostly small "
     "shell or PHP wrappers callable by users and the UI.",
     ""),
    ("src/usr/local/captiveportal", "Captive portal assets",
     "HTML/PHP assets served by the captive portal — login page templates, "
     "error pages, and helper scripts that interact with `captiveportal.inc`.",
     "services/captiveportal/index.html"),
    ("src/usr/local/etc", "App-local /usr/local/etc",
     "Application-local configuration shipped to `/usr/local/etc` "
     "(non-system config installed alongside ports/packages).",
     ""),
    ("src/usr/local/etc/pkg", "pkg(8) configuration",
     "FreeBSD `pkg(8)` configuration shipped at `/usr/local/etc/pkg`.",
     ""),
    ("src/usr/local/etc/pkg/repos", "pkg repos",
     "pfSense-flavored `pkg(8)` repository definitions. Points the "
     "appliance at Netgate's signed package repos for the pfSense base "
     "system and add-on packages.",
     "packages/index.html"),
    ("src/usr/local/pfSense", "pfSense PHP classes / namespace",
     "Modern (PSR-style, Composer-loaded) PHP classes that newer pfSense "
     "code uses instead of the legacy `*.inc` library. Loaded via the "
     "Composer vendor symlink at the repo root.",
     ""),
    ("src/usr/local/pfSense/include", "Composer include root",
     "Composer-loaded include root for the `pfSense\\` PHP namespace. "
     "Contains `Services/`, the bundled `vendor/` symlink target, and "
     "other PSR-autoloaded code.",
     ""),
    ("src/usr/local/pfSense/include/Services", "Service classes",
     "PHP service classes that wrap operating-system subsystems "
     "(filesystem providers, packaging, etc.). Newer code uses these "
     "instead of direct shell-outs from `*.inc` files.",
     ""),
    ("src/usr/local/pfSense/include/Services/Filesystem", "Filesystem service",
     "Filesystem abstraction — used by parts of the UI that need a "
     "pluggable view of disk/dataset state (UFS vs. ZFS, etc.).",
     ""),
    ("src/usr/local/pfSense/include/Services/Filesystem/Provider", "Filesystem providers",
     "Concrete filesystem providers (one class per backing FS such as UFS "
     "or ZFS). They expose dataset/snapshot/usage operations to the "
     "service layer.",
     ""),
    ("src/usr/local/pfSense/include/www", "Web include helpers",
     "Composer-loaded helpers consumed by the PHP web UI.",
     ""),
    ("src/usr/local/pkg", "Legacy XML package manifests",
     "Legacy pfSense package XML manifests — used by the old pfSense "
     "packages system (`pfsense-packages`). Mostly historical now that "
     "packages ship via Netgate's pkg repo.",
     "packages/index.html"),
    ("src/usr/local/sbin", "Admin binaries",
     "Privileged CLI tools shipped at `/usr/local/sbin`. Includes "
     "pfSense-specific admin scripts and helpers invoked by the "
     "webConfigurator and `rc.*` scripts.",
     ""),
    ("src/usr/local/share", "Shared data",
     "Read-only shared data shipped at `/usr/local/share` — locale "
     "translations, ASCII art, Kea hook scripts, signing keys, sample "
     "RADIUS dictionaries, SSL CA data, etc.",
     ""),
    ("src/usr/local/share/kea", "Kea DHCP support",
     "Support files for the Kea DHCP server (pfSense's modern DHCP "
     "backend, replacing ISC dhcpd).",
     "services/dhcp/index.html"),
    ("src/usr/local/share/kea/scripts", "Kea scripts",
     "Helper scripts invoked by Kea hooks (lease change handlers, "
     "high-availability hooks, etc.).",
     "services/dhcp/index.html"),
    ("src/usr/local/share/locale", "Translations (i18n)",
     "Per-language gettext message catalogs (`LC_MESSAGES/pfSense.mo`). "
     "Translations are sourced from Weblate / Zanata; see `zanata.xml` "
     "at the repo root. Each subdirectory is one locale; the `pot/` "
     "directory holds the source template.",
     ""),
    ("src/usr/local/share/pfSense", "pfSense-specific shared data",
     "Read-only shared data scoped to pfSense — ASCII-art splash, "
     "trusted signing keys for pkg, RADIUS dictionaries, default SSL "
     "material, etc.",
     ""),
    ("src/usr/local/share/pfSense/ascii-art", "Boot ASCII art",
     "ASCII-art banners shown by the installer/boot console.",
     ""),
    ("src/usr/local/share/pfSense/keys", "Signing keys",
     "Public keys used to validate pfSense's signed package repos.",
     ""),
    ("src/usr/local/share/pfSense/keys/pkg", "pkg keys",
     "pkg(8) signing keys (trusted/revoked) bundled with the image.",
     ""),
    ("src/usr/local/share/pfSense/keys/pkg/revoked", "Revoked pkg keys",
     "Keys explicitly revoked — `pkg` refuses repos signed with these.",
     ""),
    ("src/usr/local/share/pfSense/keys/pkg/trusted", "Trusted pkg keys",
     "Public keys trusted for pfSense pkg repo signature validation.",
     ""),
    ("src/usr/local/share/pfSense/radius", "RADIUS dictionaries",
     "Default RADIUS dictionary files shipped for the captive portal "
     "and IPsec/OpenVPN RADIUS auth.",
     "services/captiveportal/captive-portal-radius.html"),
    ("src/usr/local/share/pfSense/ssl", "Default SSL material",
     "Default SSL/TLS material (sample certs/keys, OpenSSL configs).",
     ""),

    # ----- WWW (web UI) -----
    ("src/usr/local/www", "webConfigurator (PHP web UI)",
     "The full pfSense web UI — every URL on the webConfigurator maps to "
     "a `*.php` file here. UI pages include `*.inc` files from "
     "`src/etc/inc/` to do real work. Static assets live in "
     "`css/`, `js/`, `vendor/`; reusable form widgets in `classes/Form/`; "
     "dashboard widgets in `widgets/`; setup wizards in `wizards/`. "
     "When adding a feature, you typically (1) add or extend an `*.inc` "
     "function and (2) add or extend a corresponding `*.php` page here.",
     "config/general-setup.html"),
    ("src/usr/local/www/apple-touch", "Apple touch icons",
     "Apple touch / favicon assets served from the web UI.",
     ""),
    ("src/usr/local/www/classes", "Form / UI PHP classes",
     "PHP classes used by web UI pages (mostly the Form builder).",
     ""),
    ("src/usr/local/www/classes/Form", "Form builder",
     "pfSense's PHP form-builder library — `Form`, `Form_Section`, "
     "`Form_Input`, `Form_Select`, `Form_Button`, etc. Almost every "
     "settings page in `www/` builds its UI by composing these objects "
     "instead of writing raw HTML.",
     ""),
    ("src/usr/local/www/csrf", "CSRF library",
     "Bundled CSRF protection library used by every webConfigurator POST "
     "endpoint.",
     ""),
    ("src/usr/local/www/css", "CSS",
     "pfSense's site CSS — the main theme files served by the "
     "webConfigurator. Theme switching happens by swapping `pfSense.css` "
     "for one of the `pfSense-*.css` variants.",
     ""),
    ("src/usr/local/www/css/fonts", "CSS fonts",
     "Webfonts used by the pfSense theme CSS.",
     ""),
    ("src/usr/local/www/includes", "WWW-local include fragments",
     "Small include fragments scoped to the web UI (as opposed to the "
     "general PHP library in `src/etc/inc/`).",
     ""),
    ("src/usr/local/www/js", "JavaScript",
     "pfSense-authored JS that powers the webConfigurator pages "
     "(dashboard, dynamic forms, log viewers, etc.). Third-party JS "
     "lives under `vendor/`.",
     ""),
    ("src/usr/local/www/shortcuts", "Page shortcuts",
     "Per-feature page shortcut definitions — the small icon group "
     "(status/log/settings) shown in the upper-right of many pages.",
     ""),
    ("src/usr/local/www/vendor", "Third-party JS/CSS vendor",
     "Bundled third-party browser libraries shipped with the UI. **Do "
     "not hand-edit individual vendor files;** if a vendor library needs "
     "an update, refresh the whole bundle from upstream.",
     ""),
    ("src/usr/local/www/vendor/bootstrap", "Bootstrap",
     "Bootstrap CSS framework used as the base look-and-feel of the UI.",
     ""),
    ("src/usr/local/www/vendor/bootstrap/css", "Bootstrap CSS", "Bootstrap CSS files.", ""),
    ("src/usr/local/www/vendor/bootstrap/js", "Bootstrap JS", "Bootstrap JS files.", ""),
    ("src/usr/local/www/vendor/d3", "d3.js",
     "d3 data-viz library — used for dashboard graphs and traffic charts.",
     ""),
    ("src/usr/local/www/vendor/d3pie", "d3pie",
     "Pie-chart wrapper around d3 used by dashboard widgets.", ""),
    ("src/usr/local/www/vendor/filebrowser", "File browser",
     "Bundled JS file-browser component (used in Diagnostics > Edit File / "
     "Backup management).", ""),
    ("src/usr/local/www/vendor/filebrowser/images", "File browser images", "Image assets for the file browser.", ""),
    ("src/usr/local/www/vendor/font-awesome", "Font Awesome",
     "Font Awesome icon set used throughout the UI.", ""),
    ("src/usr/local/www/vendor/font-awesome/css", "Font Awesome CSS", "Font Awesome CSS.", ""),
    ("src/usr/local/www/vendor/font-awesome/webfonts", "Font Awesome fonts", "Font Awesome webfont files.", ""),
    ("src/usr/local/www/vendor/jquery", "jQuery",
     "jQuery core — depended on by most pfSense JS code and many other "
     "vendor libs here.", ""),
    ("src/usr/local/www/vendor/jquery-treegrid", "jQuery TreeGrid",
     "jQuery TreeGrid plugin used by NAT/firewall rule list views.", ""),
    ("src/usr/local/www/vendor/jquery-treegrid/css", "jQuery TreeGrid CSS", "TreeGrid CSS.", ""),
    ("src/usr/local/www/vendor/jquery-treegrid/examples", "TreeGrid examples", "Upstream examples — not used at runtime.", ""),
    ("src/usr/local/www/vendor/jquery-treegrid/examples/bootstrap-2.3.2", "TreeGrid example (bootstrap 2.3.2)", "Upstream example — not used at runtime.", ""),
    ("src/usr/local/www/vendor/jquery-treegrid/examples/bootstrap-2.3.2/css", "TreeGrid example CSS", "Upstream example CSS — not used at runtime.", ""),
    ("src/usr/local/www/vendor/jquery-treegrid/examples/bootstrap-2.3.2/img", "TreeGrid example imgs", "Upstream example images — not used at runtime.", ""),
    ("src/usr/local/www/vendor/jquery-treegrid/examples/bootstrap-2.3.2/js", "TreeGrid example JS", "Upstream example JS — not used at runtime.", ""),
    ("src/usr/local/www/vendor/jquery-treegrid/img", "TreeGrid img", "TreeGrid expand/collapse icon images.", ""),
    ("src/usr/local/www/vendor/jquery-treegrid/js", "TreeGrid JS", "TreeGrid runtime JS.", ""),
    ("src/usr/local/www/vendor/jquery-ui", "jQuery UI",
     "jQuery UI widget set (dialogs, datepickers, drag/drop).", ""),
    ("src/usr/local/www/vendor/jquery-ui/images", "jQuery UI images", "jQuery UI sprite/image assets.", ""),
    ("src/usr/local/www/vendor/jquery-ui/themes", "jQuery UI themes", "jQuery UI theme bundles.", ""),
    ("src/usr/local/www/vendor/jquery-ui/themes/dark-hive", "jQuery UI dark-hive theme", "Dark theme variant.", ""),
    ("src/usr/local/www/vendor/jquery-ui/themes/dark-hive/images", "dark-hive images", "Dark theme images.", ""),
    ("src/usr/local/www/vendor/jquery-ui/themes/smoothness", "jQuery UI smoothness theme", "Default light theme variant.", ""),
    ("src/usr/local/www/vendor/jquery-ui/themes/smoothness/images", "smoothness images", "Light theme images.", ""),
    ("src/usr/local/www/vendor/js-cookie", "js-cookie",
     "Tiny JS library for reading/writing cookies (UI state, theme "
     "preference).", ""),
    ("src/usr/local/www/vendor/nvd3", "NVD3",
     "NVD3 chart library — wraps d3 for reusable charts.", ""),
    ("src/usr/local/www/vendor/sortable", "Sortable",
     "Bundled JS for drag-to-reorder lists (rule reordering, etc.).", ""),
    ("src/usr/local/www/vendor/tree", "Tree",
     "Bundled tree-view JS library.", ""),
    ("src/usr/local/www/vendor/visibility", "visibility.js",
     "Wrapper around the Page Visibility API — used to throttle dashboard "
     "polling when the tab is hidden.", ""),
    ("src/usr/local/www/widgets", "Dashboard widgets",
     "Dashboard widget framework. The dashboard at `/index.php` is "
     "composed of widgets defined here (system info, interfaces, "
     "services, traffic graphs, etc.).",
     "monitoring/dashboard.html"),
    ("src/usr/local/www/widgets/include", "Widget includes",
     "Per-widget include files (config, render glue).", ""),
    ("src/usr/local/www/widgets/javascript", "Widget JS", "Per-widget JS used by the dashboard widgets.", ""),
    ("src/usr/local/www/widgets/widgets", "Widget definitions",
     "The actual widget definitions — one PHP file per dashboard widget. "
     "To add a new dashboard widget you add a file here plus matching "
     "include/JS under the sibling directories.",
     "monitoring/dashboard.html"),
    ("src/usr/local/www/wizards", "Setup wizards",
     "XML/PHP setup wizards (e.g. the initial Setup Wizard, OpenVPN "
     "wizard). The XML files describe the wizard steps and pfSense "
     "renders them via the wizard runner under `www/`.",
     "config/setup-wizard.html"),

    # ----- TESTS -----
    ("tests", "Repository tests",
     "Repository-level tests (PHPUnit / lint glue). Used by CI to "
     "smoke-test PHP changes; not the same as in-product runtime tests.",
     ""),

    # ----- TOOLS -----
    ("tools", "Build & dev tools",
     "Out-of-tree build, packaging, and developer tooling. Not shipped "
     "to the appliance — used by `build.sh` and the Netgate release "
     "pipeline.",
     "development/development-environment/index.html"),
    ("tools/conf", "Build configuration",
     "Static config files consumed by the build system.", ""),
    ("tools/conf/pfPorts", "pfSense port overrides",
     "Per-port configuration overrides for FreeBSD ports that pfSense "
     "builds with custom options — Makefile fragments, patches, OPTIONS "
     "settings, and metadata for the packages that ship in the pfSense "
     "image.",
     "packages/index.html"),
    ("tools/installer", "Installer plumbing",
     "Helpers and templates used by the FreeBSD-based pfSense installer.",
     "install/index.html"),
    ("tools/rector", "PHP rector configuration",
     "Custom Rector rules — Rector is a PHP automated-refactoring tool. "
     "pfSense uses it to mass-rewrite legacy patterns (e.g. unsafe array "
     "indexing) into safer ones across the PHP codebase.",
     ""),
    ("tools/rector/src", "Rector rule source", "Source tree for pfSense's custom Rector rules.", ""),
    ("tools/rector/src/Rector", "Rector rule classes", "PHP classes implementing custom Rector rules.", ""),
    ("tools/rector/src/Rector/Rules", "Rector rule packs", "Grouped rule packs that Rector applies to the PHP tree.", ""),
    ("tools/rector/tests", "Rector tests", "Tests covering custom Rector rules.", ""),
    ("tools/rector/tests/Rector", "Rector rule tests", "Per-rule test suites.", ""),
    ("tools/rector/tests/Rector/ArrayGetExprRector", "ArrayGetExprRector tests",
     "Tests for the `ArrayGetExprRector` rule (safe-indexing rewrites).", ""),
    ("tools/rector/tests/Rector/ArrayGetExprRector/Config", "ArrayGetExprRector config", "Rector configuration used by the test.", ""),
    ("tools/rector/tests/Rector/ArrayGetExprRector/var_config", "var_config fixtures", "Fixture directory for `$config[...]` rewrite tests.", ""),
    ("tools/rector/tests/Rector/ArrayGetExprRector/var_config/Fixture", "var_config Rector fixtures", "Before/after PHP fixtures that the rule must transform.", ""),
    ("tools/rector/tests/Rector/ArrayGetExprRector/var_g", "var_g fixtures", "Fixture directory for `$g[...]` rewrite tests.", ""),
    ("tools/rector/tests/Rector/ArrayGetExprRector/var_g/Fixture", "var_g Rector fixtures", "Before/after PHP fixtures that the rule must transform.", ""),
    ("tools/scripts", "Build scripts",
     "Miscellaneous build/release helper scripts.",
     "development/development-environment/index.html"),
    ("tools/templates", "Image / pkg templates",
     "Templates expanded by the build system to produce final package "
     "manifests, OVF metadata, and pkg-repo descriptors.",
     ""),
    ("tools/templates/core_pkg", "Core package templates",
     "Per-core-package templates: each subdirectory (`base/`, `boot/`, "
     "`kernel/`, `kernel-debug/`, `kernel-symbols/`, `u-boot/`, "
     "`default-config/`, `default-config-serial/`, `_license/`) becomes a "
     "core pkg in the pfSense pkg repo.",
     "packages/index.html"),
    ("tools/templates/core_pkg/_license", "Core pkg license template", "Shared license fragment included by core pkg templates.", ""),
    ("tools/templates/core_pkg/base", "pfSense-base pkg", "Template for the `pfSense-base` core pkg (the base userland).", ""),
    ("tools/templates/core_pkg/base/metadir", "pfSense-base metadir", "pkg metadata (manifest fragments, scripts) for `pfSense-base`.", ""),
    ("tools/templates/core_pkg/boot", "pfSense-boot pkg", "Template for the `pfSense-boot` core pkg (boot loader bits).", ""),
    ("tools/templates/core_pkg/boot/metadir", "pfSense-boot metadir", "pkg metadata for `pfSense-boot`.", ""),
    ("tools/templates/core_pkg/default-config", "Default config pkg", "Template for the default-config core pkg (factory `config.xml`).", ""),
    ("tools/templates/core_pkg/default-config/metadir", "Default config metadir", "pkg metadata for the default-config core pkg.", ""),
    ("tools/templates/core_pkg/default-config-serial", "Default config (serial) pkg", "Default-config variant for serial-console-first builds.", ""),
    ("tools/templates/core_pkg/default-config-serial/metadir", "Default config (serial) metadir", "pkg metadata for the serial default-config core pkg.", ""),
    ("tools/templates/core_pkg/kernel", "pfSense-kernel pkg", "Template for the kernel core pkg.", ""),
    ("tools/templates/core_pkg/kernel/metadir", "pfSense-kernel metadir", "pkg metadata for the kernel core pkg.", ""),
    ("tools/templates/core_pkg/kernel-debug", "pfSense-kernel-debug pkg", "Template for the debug-kernel core pkg.", ""),
    ("tools/templates/core_pkg/kernel-debug/metadir", "pfSense-kernel-debug metadir", "pkg metadata for the debug-kernel core pkg.", ""),
    ("tools/templates/core_pkg/kernel-symbols", "pfSense-kernel-symbols pkg", "Template for the kernel-symbols core pkg.", ""),
    ("tools/templates/core_pkg/kernel-symbols/metadir", "pfSense-kernel-symbols metadir", "pkg metadata for the kernel-symbols core pkg.", ""),
    ("tools/templates/core_pkg/u-boot", "pfSense-u-boot pkg", "Template for the u-boot core pkg (arm/embedded boot loader).", ""),
    ("tools/templates/core_pkg/u-boot/metadir", "pfSense-u-boot metadir", "pkg metadata for the u-boot core pkg.", ""),
    ("tools/templates/custom_logos", "Custom logos",
     "Per-platform custom logos used by builders that re-skin pfSense for "
     "Netgate hardware.", ""),
    ("tools/templates/custom_logos/NYI", "Logos NYI", "Placeholder logo bucket (not yet implemented).", ""),
    ("tools/templates/ovf", "OVF templates",
     "VMware OVF descriptor templates used when producing virtual-appliance "
     "images.", ""),
    ("tools/templates/pkg_repos", "pkg repo templates",
     "Template `pkg(8)` repository descriptor (`pfSense.conf`) — expanded "
     "per release/architecture to point appliances at the correct signed "
     "repo.", ""),
]

# Build a longest-prefix lookup
PROFILES.sort(key=lambda x: -len(x[0]))


def lookup_profile(rel: str) -> tuple[str, str, str, str]:
    for prefix, title, desc, doc in PROFILES:
        if prefix == rel:
            return (prefix, title, desc, doc)
    # Fall back to closest ancestor prefix
    for prefix, title, desc, doc in PROFILES:
        if prefix == "":
            continue
        if rel == prefix or rel.startswith(prefix + "/"):
            return (prefix, title, desc, doc)
    # Default — should only happen for unmapped locale leaves
    return ("", "Locale catalog (LC_MESSAGES)" if rel.endswith("/LC_MESSAGES")
            else "Locale", "", "")


def is_locale_leaf(rel: str) -> bool:
    # src/usr/local/share/locale/<locale>            -> 5 slashes
    # src/usr/local/share/locale/<locale>/LC_MESSAGES -> 6 slashes
    return rel.startswith("src/usr/local/share/locale/") and (
        rel.count("/") in (5, 6)
    )


def render(rel: str, abs_path: Path) -> str:
    if is_locale_leaf(rel):
        locale = rel.split("/")[5]
        if rel.endswith("LC_MESSAGES"):
            title = f"`{locale}` gettext catalog"
            desc = (
                f"Compiled gettext message catalog (`pfSense.mo`) for the "
                f"`{locale}` locale. Translations are sourced from Weblate / "
                "Zanata (see `zanata.xml` at the repo root); the `.mo` file is "
                "regenerated from upstream translation data."
            )
        else:
            title = f"`{locale}` locale"
            desc = (
                f"Translations for the `{locale}` locale. Contains "
                "`LC_MESSAGES/pfSense.mo`."
            )
        doc = ""
    else:
        prefix, title, desc, doc = lookup_profile(rel)

    display_path = "/" if rel == "" else f"/{rel}"
    upstream_url = (
        f"https://github.com/pfsense/pfsense/tree/master{display_path}"
        if rel
        else "https://github.com/pfsense/pfsense"
    )

    # Short inventory: top-level subdirs and a few representative files.
    try:
        entries = sorted(abs_path.iterdir())
    except OSError:
        entries = []
    subdirs = [e.name for e in entries if e.is_dir() and not e.name.startswith(".")]
    files = [e.name for e in entries if e.is_file() and not e.name.startswith(".")]
    files = [f for f in files if f != "CLAUDE.md"]

    inventory_lines: list[str] = []
    if subdirs:
        inventory_lines.append(
            "- Subdirectories: " + ", ".join(f"`{d}/`" for d in subdirs[:20])
            + (" …" if len(subdirs) > 20 else "")
        )
    if files:
        inventory_lines.append(
            "- Files: " + ", ".join(f"`{f}`" for f in files[:15])
            + (" …" if len(files) > 15 else f" ({len(files)} files)")
        )
    if not subdirs and not files:
        inventory_lines.append("- (empty)")
    inventory = "\n".join(inventory_lines)

    doc_line = ""
    if doc:
        doc_line = f"\n**Netgate docs**: {DOCS_BASE}{doc}\n"

    return f"""# {title}

**Path**: `{display_path}` (in the pfSense source tree, this lands at `{display_path}` on the appliance when the dir is under `src/`).

**Upstream**: {upstream_url}
{doc_line}
## Purpose

{desc}

## Inventory

{inventory}

---

*Auto-generated for N-MultiCloud's pfSense fork. Regenerate with the script in this fork's commit history if the upstream tree changes.*
"""


def main() -> int:
    written = 0
    for dirpath, dirnames, _ in os.walk(ROOT):
        # Skip .git tree
        dirnames[:] = [d for d in dirnames if d != ".git"]
        abs_dir = Path(dirpath)
        rel = abs_dir.relative_to(ROOT).as_posix()
        if rel == ".":
            rel = ""
        target = abs_dir / "CLAUDE.md"
        target.write_text(render(rel, abs_dir), encoding="utf-8")
        written += 1
    print(f"Wrote {written} CLAUDE.md files under {ROOT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
