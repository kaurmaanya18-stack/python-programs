import numpy as np

print("========================================")
print("    SCIENTIFIC DATA PROCESSING TOOL")
print("========================================")

n = int(input("\nHow many readings do you want to enter? "))

values = []
for i in range(1, n + 1):
    val = float(input(f"Enter reading {i}: "))
    values.append(val)

readings = np.array(values, dtype=float)
baseline = np.zeros(n, dtype=float)

print("\n--- Array Details ---")
print(f"Original Readings : {readings}")
print(f"Dimensions (ndim) : {readings.ndim}")
print(f"Shape             : {readings.shape}")
print(f"Total Items (size): {readings.size}")
print(f"Data Type (dtype) : {readings.dtype}")
print(f"Baseline (Zeros)  : {baseline}")

print("\n--- Adjust Readings ---")
offset = float(input("Enter adjustment value to add (e.g., 2.5): "))
factor = float(input("Enter multiplier value to scale (e.g., 1.5): "))

added = readings + offset
scaled = readings * factor

print("\n--- Adjusted Arrays ---")
print(f"After adding {offset}      : {added}")
print(f"After multiplying by {factor}: {scaled}")
