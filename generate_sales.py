import pandas as pd
import random
import os

os.makedirs("data", exist_ok=True)

medicines = ["Paracetamol", "Ibuprofen", "Antibiotic", "Cough Syrup", "Vitamins"]

data = []

for i in range(1, 51):
    data.append([
        i,
        random.choice(medicines),
        pd.Timestamp.today() - pd.Timedelta(days=random.randint(0, 10)),
        random.randint(1, 20)
    ])

df = pd.DataFrame(data, columns=["id", "medicine", "date", "units_sold"])

df.to_csv("data/sales.csv", index=False)

print("✅ sales.csv created!")