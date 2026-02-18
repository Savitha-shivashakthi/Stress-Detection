# generate_stress_data.py

import pandas as pd
import random

def generate_label(avg_score):
    if avg_score <= 1.5:
        return "Low"
    elif avg_score <= 2.5:
        return "Moderate"
    else:
        return "High"

data = []
for _ in range(150):  # You can increase this to 500+ if needed
    q_values = [random.randint(0, 4) for _ in range(5)]
    avg = sum(q_values) / 5
    label = generate_label(avg)
    data.append(q_values + [label])

df = pd.DataFrame(data, columns=['q1', 'q2', 'q3', 'q4', 'q5', 'stress_level'])
df.to_csv("stress_data.csv", index=False)
print("✅ stress_data.csv generated with", len(df), "records.")
