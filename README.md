# RainViewer Radar – Kiosk Satellite Plugin

A native dashboard card plugin for [Kiosk Satellite](https://github.com/jxlarrea/kiosk-satellite) that displays an animated weather radar GIF from Home Assistant (e.g., `image.rainviewer_radar_gif` or `camera.rainviewer_radar` provided by [ha-rainviewer-radar-cam](https://github.com/it00x32/ha-rainviewer-radar-cam)).

## Features

- Native Kiosk Satellite dashboard card (`Information → RainViewer Radar`) without WebView overhead.
- Supports Home Assistant `image.*` and `camera.*` entities.
- Configurable title, optional header, and corner radius.

## Installation

1. In Kiosk Satellite, open **Settings → Plugin Manager → Add plugin**.
2. Enter the repository URL: `https://github.com/it00x32/kiosk-satellite-rainviewer-radar`.
3. Confirm **Trust and install**, enable the plugin, and add the **RainViewer Radar** card in the Native Dashboard editor (selecting your `image.rainviewer_radar_gif` entity).
