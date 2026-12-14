import numpy as np

print("========================================")
print("       IMAGE DATA PROCESSING TOOL")
print("========================================")

image = np.arange(10, 170, 10).reshape(4, 4)

print("\n--- 1. Original 4x4 Pixel Grid ---")
print(image)
print(f"Shape      : {image.shape}")
print(f"Dimensions : {image.ndim}")

print("\n--- 2. Pixel Indexing ---")
print(f"Top-left pixel [0, 0]   : {image[0, 0]}")
print(f"Bottom-right [-1, -1]   : {image[-1, -1]}")

row = int(input("Enter row index (0-3) to inspect: "))
col = int(input("Enter column index (0-3) to inspect: "))
if 0 <= row <= 3 and 0 <= col <= 3:
    print(f"Pixel at ({row}, {col}) = {image[row, col]}")
else:
    print("[ERROR] Row and column indices must be between 0 and 3.")

print("\n--- 3. Slicing & Cropping ---")
slice_col = int(input("Enter column index (0-3) to extract full column: "))
if 0 <= slice_col <= 3:
    print(f"Column {slice_col} pixels: {image[:, slice_col]}")
else:
    print("[ERROR] Column index must be between 0 and 3.")

crop = image[:2, :2].copy()
print("\nCropped Top-Left 2x2 Region:")
print(crop)

boost = int(input("Enter brightness value to add to cropped patch (e.g., 15): "))
brightened = crop + boost
print("Brightened Crop:")
print(brightened)
print(f"Original Image Top-Left [0, 0] Unchanged: {image[0, 0]}")

print("\n--- 4. Reshaping & Orientation ---")
reshaped = image.reshape(2, 8)
print("Reshaped (2x8):")
print(reshaped)

transposed = image.T
print("Transposed (.T):")
print(transposed)

flattened = image.flatten()
print(f"Flattened Back to 1D: {flattened}")
print(f"Flattened Shape     : {flattened.shape}")
