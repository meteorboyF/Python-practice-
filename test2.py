import numpy as np
import pandas as pd
import matplotlib.pyplot as plt   # Correct import for plotting

# Step 1: NumPy array of step data
steps = np.array([
    [5000, 7000, 6500, 8000, 7200, 6000, 7500],
    [3000, 4000, 3500, 5000, 4200, 3800, 4500],
    [9000, 8500, 9200, 8800, 9100, 8700, 9400],
    [7000, 7500, 7200, 7700, 7400, 7300, 7600],
    [10000, 10500, 9800, 10200, 10100, 9900, 10300],
    [4000, 4500, 4200, 4800, 4600, 4300, 4700]
])

# Step 2: Calculate total steps per user
total_steps = steps.sum(axis=1)   # sum across columns (days) for each user

# Step 3: Create DataFrame
users = ["Alice", "Bob", "Charlie", "David", "Eva", "Frank"]
columns = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]   # Days

# Create DataFrame with days
df = pd.DataFrame(steps, columns=columns)

# Add 'User' and 'TotalSteps' columns
df["User"] = users
df["TotalSteps"] = total_steps

# Reorder columns for better readability
df = df[columns + ["User", "TotalSteps"]]

print(df)

# Step 4: Plot bar chart of total steps
plt.figure(figsize=(10,6))
plt.bar(df["User"], df["TotalSteps"], color='skyblue')  # x=user names, y=total steps
plt.title("Total Weekly Steps of Users")
plt.xlabel("User")
plt.ylabel("Total Steps")
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()
