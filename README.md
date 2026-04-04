# Hugo's Truck Game 🚛

A simple, fun 3D truck driving game built for young kids. Drive a big yellow truck around a circular road, smash trees and houses, and honk the airhorn!

Built with Three.js — runs entirely in the browser, no installation needed.

![Hugo's Truck Game](wheel1.png)

## Features

- 3D truck with independently spinning wheels
- Drive around a circular road with a grass field
- Smash destructible trees and houses — they fly apart on impact
- Realistic layered crash sound effects
- Engine sound that revs up and down with speed
- Air horn (Enter key or 📯 button)
- Mouse drag to orbit the camera around the truck
- On-screen buttons for mobile/tablet play
- Objects respawn after a few seconds

## Controls

| Action | Keyboard | On-screen |
|--------|----------|-----------|
| Drive forward | Arrow Up / W | 🟢 |
| Reverse / Brake | Arrow Down / S | 🛑 |
| Steer left | Arrow Left / A | ⬅️ |
| Steer right | Arrow Right / D | ➡️ |
| Air horn | Enter | 📯 |
| Orbit camera | Click + drag | Touch + drag |

## Files

```
Hugo Game-1/
├── index.html       # The entire game (HTML + CSS + JavaScript)
├── truck_body.glb   # Truck model without wheels
└── wheel.glb        # Single wheel model (cloned × 4)
```

## Running the Game

Because the game loads `.glb` model files, it must be served over HTTP — you can't just open `index.html` directly from your file system.

**Option 1 — Python (quickest)**
```bash
cd "Hugo Game-1"
python -m http.server 8080
```
Then open `http://localhost:8080` in your browser.

**Option 2 — VS Code**
Install the [Live Server](https://marketplace.visualstudio.com/items?itemName=ritwickdey.LiveServer) extension, right-click `index.html` → *Open with Live Server*.

**Option 3 — Node.js**
```bash
npx serve "Hugo Game-1"
```

## How It Works

The game is a single HTML file using [Three.js](https://threejs.org/) for 3D rendering and the Web Audio API for all sounds — no game engine, no build step, no dependencies to install.

- **3D rendering** — Three.js wraps WebGL; the scene contains a ground plane, circular road, trees, houses, and the truck
- **Truck** — loaded from two separate GLB files (body + wheel); four wheel pivot groups handle clean axle rotation
- **Physics** — simple speed/friction/steering values updated each frame; no physics engine
- **Collision detection** — circle-overlap checks (distance between truck centre and object centre)
- **Destruction** — each object part gets a velocity vector on impact; gravity is applied each frame; objects respawn after ~5 seconds
- **Sound** — all audio is synthesised in real time using Web Audio oscillators and noise buffers (no audio files)
- **Camera** — follows behind the truck with lerp smoothing; mouse drag orbits around it

## Tech Stack

- [Three.js r164](https://threejs.org/) — 3D graphics
- [GLTFLoader](https://threejs.org/docs/#examples/en/loaders/GLTFLoader) — loading `.glb` models
- Web Audio API — engine sound, airhorn, crash effects
- Vanilla JavaScript — no frameworks

## Models

Truck body and wheel models were created with [Meshy](https://www.meshy.ai/) and exported as GLB files.

## Credits

Built by **Hugo and Sebastian Grey**
