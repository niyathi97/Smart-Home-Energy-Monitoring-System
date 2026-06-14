import random
import time
import pandas as pd
from datetime import datetime
import os

# CSV file path
file_path = "../data/energy_logs.csv"

# Electricity rate (₹ per kWh)
RATE = 8

# Create CSV file if not exists
if not os.path.exists(file_path):
    df = pd.DataFrame(columns=[
        "Timestamp",
        "Voltage",
        "Current",
        "Power",
        "Energy_kWh",
        "Cost",
        "Alert"
    ])
    df.to_csv(file_path, index=False)

total_energy = 0

while True:

    # Simulated sensor values
    voltage = random.randint(220, 240)      # Volts
    current = round(random.uniform(0.5, 8.0), 2)  # Amperes

    # Power Calculation
    power = round(voltage * current, 2)     # Watts

    # Energy Calculation (for 5 seconds)
    energy = power * (5 / 3600) / 1000      # kWh
    total_energy += energy

    # Cost Calculation
    cost = round(total_energy * RATE, 2)

    # Alert Logic
    if power > 1000:
        alert = "⚠ High Consumption"
    else:
        alert = "Normal ✅"

    # Display Output
    print("\n===== Smart Home Energy Monitor =====")
    print(f"Voltage      : {voltage} V")
    print(f"Current      : {current} A")
    print(f"Power        : {power} W")
    print(f"Energy Used  : {total_energy:.4f} kWh")
    print(f"Cost         : ₹{cost}")
    print(f"Alert        : {alert}")

    # Save to CSV
    data = {
        "Timestamp": datetime.now(),
        "Voltage": voltage,
        "Current": current,
        "Power": power,
        "Energy_kWh": round(total_energy, 4),
        "Cost": cost,
        "Alert": alert
    }

    pd.DataFrame([data]).to_csv(
        file_path,
        mode="a",
        header=False,
        index=False
    )

    time.sleep(5)