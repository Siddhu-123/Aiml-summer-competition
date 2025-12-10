import cv2
import numpy as np
import matplotlib.pyplot as plt

# Paths to your RGB and depth images
rgb_path = "RGBImages/RGB_1.png"
depth_path = "DepthImages/Depth_1.png"

# Read images
rgb = cv2.imread(rgb_path)
rgb = cv2.cvtColor(rgb, cv2.COLOR_BGR2RGB)  # Convert to RGB
depth = cv2.imread(depth_path, cv2.IMREAD_UNCHANGED)  # 16-bit depth image

print("RGB shape:", rgb.shape)
print("Depth shape:", depth.shape)
print("Depth dtype:", depth.dtype)
print(f"Depth min={depth.min()}, max={depth.max()}")

# Normalize depth for visualization only
depth_vis = (depth / depth.max() * 255).astype(np.uint8)

# Interactive depth query function
def onclick(event):
    if event.xdata is None or event.ydata is None:
        return
    x, y = int(event.xdata), int(event.ydata)
    if 0 <= y < depth.shape[0] and 0 <= x < depth.shape[1]:
        depth_value = depth[y, x]
        print(f"Pixel (x={x}, y={y}) → depth raw value = {depth_value}")
        
        # Convert to millimetres/metres if calibrated (example assumes 1 unit ≈ 1 mm)
        depth_mm = depth_value
        depth_m = depth_value / 1000.0
        print(f"Approx depth: {depth_mm:.1f} mm ({depth_m:.3f} m)")
    else:
        print(f"Clicked point (x={x}, y={y}) is outside image bounds.")
    
    # Convert to millimetres/metres if calibrated (example assumes 1 unit ≈ 1 mm)
    depth_mm = depth_value
    depth_m = depth_value / 1000.0
    print(f"Approx depth: {depth_mm:.1f} mm ({depth_m:.3f} m)")

# Display image for clicking
fig, ax = plt.subplots()
ax.imshow(rgb)
ax.set_title("Click any point to see depth")
cid = fig.canvas.mpl_connect('button_press_event', onclick)
plt.show()
