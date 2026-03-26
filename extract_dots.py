import cv2
import numpy as np
import base64
import json

# Load the user's map image
img = cv2.imread('world_map.png')
# Convert to grayscale
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
# Mask out green dots (hue 40-80, high saturation and value)
mask = cv2.inRange(hsv, (40, 50, 50), (80, 255, 255))
# Optional: find connected components to get dot centers
num_labels, labels_im, stats, centroids = cv2.connectedComponentsWithStats(mask, connectivity=8)

# The background is label 0. The rest are dots.
print(f"Detected {num_labels - 1} dots in the image.")

dots = []
width = img.shape[1]
height = img.shape[0]

for i in range(1, num_labels):
    x, y = centroids[i]
    # Filter tiny noise
    if stats[i, cv2.CC_STAT_AREA] < 2:
        continue
    # Convert pixel (x, y) to (lat, lon) assuming Equirectangular projection
    # Bounding box of the map
    # We can just map x: 0->width to lon -180->180
    # Map y: 0->height to lat 90->-90
    lon = (x / width) * 360 - 180
    lat = 90 - (y / height) * 180
    dots.append([round(lat, 2), round(lon, 2)])

print(f"Extracted {len(dots)} valid dots.")

# Write dots to a JS file
js_content = f"// Generated from world_map.png (V5.0 Gold Standard)\\nconst EXTRACTED_DOTS = {json.dumps(dots)};\\n"
with open("extracted_map.js", "w") as f:
    f.write(js_content)

print("Saved to extracted_map.js")
