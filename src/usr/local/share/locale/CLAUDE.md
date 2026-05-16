# Translations (i18n)

**Path**: `/src/usr/local/share/locale` (in the pfSense source tree, this lands at `/src/usr/local/share/locale` on the appliance when the dir is under `src/`).

**Upstream**: https://github.com/pfsense/pfsense/tree/master/src/usr/local/share/locale

## Purpose

Per-language gettext message catalogs (`LC_MESSAGES/pfSense.mo`). Translations are sourced from Weblate / Zanata; see `zanata.xml` at the repo root. Each subdirectory is one locale; the `pot/` directory holds the source template.

## Inventory

- Subdirectories: `af/`, `ar/`, `bg/`, `bs/`, `ca/`, `cs/`, `da/`, `de_DE/`, `el/`, `en_US/`, `es/`, `es_AR/`, `es_ES/`, `es_MX/`, `et/`, `fa/`, `fi/`, `fr_FR/`, `he/`, `hi/` …

---

*Auto-generated for N-MultiCloud's pfSense fork. Regenerate with the script in this fork's commit history if the upstream tree changes.*
