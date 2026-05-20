import numpy as np
import json

# 1. Load the massive table
data = np.load("mgold_61_6521.npz")
matrix = data[data.files[0]] # Grabs the array from the .npz file

# 2. Load your specific layout file
with open("C:\\Users\\varsh\\Desktop\\Varsha\\Lab_EEG\\2025_FaPra_cVEP\\data\\decoder_subset_layout.json", "r") as f:
    layout_data = json.load(f)

subset = layout_data["subset"]

# 3. Print the 4 specific arrays for Unity
for i in range(4):
    row_index = subset[i]
    print(f"--- TARGET {i + 1} (Row {row_index} in the master file) ---")
    
    # Convert it to a standard Python list so you can copy-paste it to Unity
    print((matrix[row_index].tolist())) 
    print("\n")