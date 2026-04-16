import pandas as pd
import random
import os

# create data folder if not exists
os.makedirs("data", exist_ok=True)

medicines = ["Paracetamol", "Ibuprofen", "Antibiotic", "Cough Syrup", "Vitamins"]

data = []

for i in range(1, 51):
    data.append([
        i,
        random.choice(medicines),
        random.randint(1, 100),
        random.randint(5, 200),
        pd.Timestamp.today() + pd.Timedelta(days=random.randint(-10, 30))
    ])

df = pd.DataFrame(data, columns=["id", "medicine", "quantity", "price", "expiry_date"])

df.to_csv("data/inventory.csv", index=False)

print("✅ inventory.csv created!")