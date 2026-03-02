import pandas as pd
import matplotlib.pyplot as plt
import glob

files = glob.glob("logs/*.csv")

if not files:
    print("No monitor file found")
    exit()

file_path = files[0]
print("Using:", file_path)

data = pd.read_csv(file_path, skiprows=1)

print("Columns:", data.columns)
print("Rows:", len(data))

# Try to find reward column automatically
reward_col = None
for col in data.columns:
    if col.lower().startswith("r"):
        reward_col = col
        break

if reward_col is None:
    print("Reward column not found!")
    exit()

plt.figure()

# Plot the reward column
plt.plot(data[reward_col], color='red', label=reward_col)

# Example: plot another column if it exists
# Replace 'another_col_name' with an actual column name in your CSV
another_col = None
for col in data.columns:
    if col.lower().startswith("l"):  # e.g., "loss" column
        another_col = col
        break

if another_col:
    plt.plot(data[another_col], color='blue', label=another_col)

plt.xlabel("Episode")
plt.ylabel("Value")
plt.title("Learning Curve")
plt.legend()  # Show the labels
plt.grid()
plt.show()