"""Analyze longmarch.png sprite sheet and group frames into animation rows."""
from PIL import Image
import numpy as np
from scipy import ndimage
import json

img = Image.open(r"E:\xmnew\codex_ui\longmarch.png")
arr = np.array(img)
alpha = arr[:, :, 3]
mask = alpha > 0

labeled, num_features = ndimage.label(mask)

components = []
for i in range(1, num_features + 1):
    coords = np.where(labeled == i)
    if len(coords[0]) > 50:
        y_min, y_max = coords[0].min(), coords[0].max()
        x_min, x_max = coords[1].min(), coords[1].max()
        w = x_max - x_min + 1
        h = y_max - y_min + 1
        components.append({
            "x": int(x_min), "y": int(y_min),
            "w": int(w), "h": int(h),
            "pixels": int(len(coords[0]))
        })

components.sort(key=lambda c: c["y"])

rows = []
current_row = []
last_y = -1000
Y_THRESHOLD = 50

for c in components:
    if c["y"] - last_y > Y_THRESHOLD and current_row:
        current_row.sort(key=lambda f: f["x"])
        rows.append(current_row)
        current_row = []
    current_row.append(c)
    last_y = c["y"]

if current_row:
    current_row.sort(key=lambda f: f["x"])
    rows.append(current_row)

print(f"Total rows found: {len(rows)}")
for i, row in enumerate(rows):
    avg_w = sum(f["w"] for f in row) / len(row)
    avg_h = sum(f["h"] for f in row) / len(row)
    print(f"Row {i}: y~{row[0]['y']}, {len(row)} frames, avg size {avg_w:.0f}x{avg_h:.0f}")
    for j, f in enumerate(row):
        print(f"  Frame {j}: ({f['x']}, {f['y']}) {f['w']}x{f['h']}")

with open(r"E:\xmnew\codex_ui\sprite_data.json", "w") as f:
    json.dump({"rows": rows, "total_frames": sum(len(r) for r in rows)}, f, indent=2)
print(f"\nSprite data saved to sprite_data.json")
