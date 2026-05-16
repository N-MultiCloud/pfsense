# Form builder

**Path**: `/src/usr/local/www/classes/Form` (in the pfSense source tree, this lands at `/src/usr/local/www/classes/Form` on the appliance when the dir is under `src/`).

**Upstream**: https://github.com/pfsense/pfsense/tree/master/src/usr/local/www/classes/Form

## Purpose

pfSense's PHP form-builder library — `Form`, `Form_Section`, `Form_Input`, `Form_Select`, `Form_Button`, etc. Almost every settings page in `www/` builds its UI by composing these objects instead of writing raw HTML.

## Inventory

- Files: `Button.class.php`, `Checkbox.class.php`, `Element.class.php`, `Group.class.php`, `Input.class.php`, `IpAddress.class.php`, `ListItem.class.php`, `MultiCheckbox.class.php`, `MultiCheckboxGroup.class.php`, `Section.class.php`, `Select.class.php`, `SelectInputCombo.class.php`, `StaticText.class.php`, `Textarea.class.php` (14 files)

---

*Auto-generated for N-MultiCloud's pfSense fork. Regenerate with the script in this fork's commit history if the upstream tree changes.*
