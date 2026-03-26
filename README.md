# Delta War Room PRO

![Delta War Room](icon.png)

A high-fidelity, hardware-accelerated global command center dashboard. Originally designed for **LG WebOS** Smart TVs, this project has been fully decoupled and can be run on any modern web browser or as an interactive desktop wallpaper.

## Features

- **Liquid-Smooth Geometry Rendering**: Utilizes a highly optimized HTML5 Canvas + CSS Hardware Acceleration rendering pipeline to display a precise 4,800-node dot-matrix globe.
- **Delta-Time Animation Engine**: Framerate-independent animation loop ensures the global news ticker and globe rotation remain butter-smooth across 60Hz, 120Hz, and 144Hz displays.
- **True Global Geolocation**: Integrates with the `ipapi.co` public API to silently fetch your current location and perfectly map it onto the 3D globe using a custom visual affine transformation (V5.4 Tracking Calibration).
- **Live Intelligence Feed**: Ingests authentic live RSS feeds from BBC World and Reuters, directly scrolling breaking news across the dashboard.
- **System Telemetry Bridge (PC)**: Includes a standalone Python server (`bridge.py`) that streams real-time CPU load, Memory usage, network status, and hardware specifications straight to the dashboard.
- **WebOS Native Integration**: When running on an LG TV, the system automatically detects the WebOS environment and pulls native hardware telemetry via the `luna://` bus instead of the Python bridge.

## Installation & Usage

### Method 1: Desktop Browser / Wallpaper Engine
1. Clone the repository.
2. (Optional) Run the Python Telemetry Bridge:
   ```bash
   python bridge.py
   ```
   *This starts a local telemetry server on port 5050.*
3. Open `index.html` in any modern web browser (or point Wallpaper Engine to `index.html`).

### Method 2: LG WebOS TV Deployment
1. Install the LG WebOS TV SDK.
2. Package the directory using the `ares-package` CLI tool:
   ```bash
   ares-package ./ 
   ```
3. Install the resulting `.ipk` file to your TV using `ares-install`.

## Project Structure

- `index.html` / `app.js` / `style.css`: The core dashboard engine.
- `bridge.py`: Python standalone server for fetching PC hardware telemetry.
- `world_map.png`: The "Gold Standard" map image used as the basis for the digital dot-matrix.
- `extract_dots.py`: The Python utility used to extract the 4,800 discrete coordinates from the `world_map.png` image.
- `extracted_data.js`: The final generated coordinate array used by the rendering engine.

## License

This project is open-sourced under the MIT License. See the [LICENSE](LICENSE) file for details.
