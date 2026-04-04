"""
Split truck1.glb into body + 4 wheels and re-export as truck_split.glb.
Wheels are identified as bottom-corner components grouped by quadrant.
"""
import trimesh
import numpy as np

# Load
scene = trimesh.load("truck1.glb")
mesh = list(scene.geometry.values())[0]
print(f"Loaded: {len(mesh.vertices)} verts, {len(mesh.faces)} faces")

# Split into disconnected components
components = mesh.split(only_watertight=False)
print(f"Components: {len(components)}")

# Overall bounds
min_y = mesh.bounds[0][1]
max_y = mesh.bounds[1][1]

# Wheels are in the bottom ~35% of the model
y_threshold = min_y + (max_y - min_y) * 0.35

# Midpoints for quadrant splitting
bottom_centers = [c.centroid for c in components if c.centroid[1] < y_threshold]
all_centers = np.array([c.centroid for c in components])
x_mid = all_centers[:, 0].mean()
z_mid = all_centers[:, 2].mean()

# Assign components to quadrants or body
quadrants = {"FL": [], "FR": [], "BL": [], "BR": []}
body_meshes = []

for i, comp in enumerate(components):
    cx, cy, cz = comp.centroid
    if cy < y_threshold:
        # Bottom component - assign to nearest wheel quadrant
        fb = "F" if cz < z_mid else "B"
        lr = "L" if cx < x_mid else "R"
        quadrants[fb + lr].append(comp)
    else:
        body_meshes.append(comp)

# Merge each quadrant into a single wheel mesh
wheel_names = {"FL": "wheel_front_left", "FR": "wheel_front_right",
               "BL": "wheel_back_left", "BR": "wheel_back_right"}

new_scene = trimesh.Scene()

# Merge body
body = trimesh.util.concatenate(body_meshes)
print(f"Body: {len(body.vertices)} verts")
new_scene.add_geometry(body, node_name="body", geom_name="body")

# Merge each wheel, center it at its own origin, record offset
for key, parts in quadrants.items():
    if not parts:
        print(f"WARNING: No parts for wheel {key}")
        continue
    wheel = trimesh.util.concatenate(parts)
    center = wheel.centroid.copy()
    # Don't re-center - keep original positions so Three.js can find them
    name = wheel_names[key]
    print(f"{name}: {len(wheel.vertices)} verts, center=({center[0]:.3f}, {center[1]:.3f}, {center[2]:.3f})")
    new_scene.add_geometry(wheel, node_name=name, geom_name=name)

# Export
out_path = "truck_split.glb"
new_scene.export(out_path)
print(f"\nExported to {out_path}")
