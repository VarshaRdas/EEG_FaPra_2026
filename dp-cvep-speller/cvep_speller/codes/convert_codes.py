import numpy as np
import json

data = np.load("mgold_61_6521.npz")
print("Keys inside the file:", data.files)

all_codes = data["codes"]

print(f"Total codes available: {all_codes.shape[0]}")
print(f"Frames per code: {all_codes.shape[1]}")

#Slicing the values to just 4 values to indicate UP/DOWN/LEFT/RIGHT
car_codes = all_codes[:4]
car_codes_list = car_codes.tolist()

#Json output
with open("unity_cvep_codes.json", "w") as f:
    json.dump(car_codes_list, f, indent=4)

print("Successfully saved unity_cvep_codes.json!")
