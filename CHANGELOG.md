# CamPi revision history

## 2026.12.20 — iPad viewer controls

### Changes

- Open **Manage** or tap a camera in the health panel. Inline camera buttons replace the iPad picker that covered the settings. The selected camera is highlighted in mint.
- Save a display name, a 180° rotation override and alert preferences for each camera on this device. These settings follow the registered camera name. Renaming it on the controller can reset local preferences.
- Inspect the last connection and 24 hours of packet loss, board temperature and wireless signal. One lost ping out of five represents 20% loss. Missing samples indicate gaps in monitoring. Wi-Fi readings require wireless telemetry.
- See health changes and recoveries during an open session. The panel keeps the last 20 notices in memory. Background push notifications are outside this release.
- Keep the last frame dimmed and marked **Reconnecting** during brief interruptions. Pausing or hiding the viewer clears the image.
- Keep seven feeds per page and allow selection across pages. The paired viewer reads camera history without administrative write access.

### Updating and checking

Follow the [controller update guide](docs/update.md). Back up local customizations before updating. Update the viewer server and page together, then reopen the viewer. No camera reset or database migration is required. The existing pairing and camera order remain in place.

Verify that the selected camera changes without opening a system picker, a saved label survives reopening, and the graphs show the selected camera. A newly installed controller may have little history.

### Validation

The inline selector was tested on an iPad. The public build retains multi-page support and has offline tests for pairing checks, camera selection beyond the first page, invalid indexes and history filtering. Private deployment profiles and credentials are excluded.
