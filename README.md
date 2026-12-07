# Area Label Sync

[![Downloads](https://img.shields.io/github/downloads/jonny5509/sync/total?label=downloads)](https://github.com/jonny5509/sync/releases) [![Version](https://img.shields.io/github/v/release/jonny5509/sync?display_name=tag&sort=semver)](https://github.com/jonny5509/sync/releases/latest) [![HACS Compatible](https://img.shields.io/badge/HACS-Compatible-41BDF5.svg)](https://hacs.xyz/)

Home Assistant custom integration that copies labels assigned to an Area onto the Devices and Entities in that Area.

> This is organisation/synchronisation only. Home Assistant labels do not grant permissions or hide entities from other users.

## Installation

1. Copy `custom_components/area_label_sync` into your Home Assistant `/config/custom_components/` directory.
2. Restart Home Assistant.
3. Go to **Settings → Devices & services → Add integration**.
4. Search for **Area Label Sync** and add it.

The integration synchronises labels on startup and when area/device/entity registry changes are detected. It only adds labels; it does not remove labels that you added manually.

## What it does

For every Area with one or more labels, the integration adds those labels to devices assigned to that Area and to entities assigned to that Area or to one of those devices.

## Limitations

- This does not implement user-specific access control.
- Labels are metadata, not security boundaries.
- Labels applied by this integration are not automatically removed if you later remove the label from an Area; review labels manually before relying on them for organisation.

## Development status

Initial implementation. Test on a backup or non-production Home Assistant instance first.