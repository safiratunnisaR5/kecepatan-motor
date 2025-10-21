import numpy as np
import pandas as pd

np.random.seed(42)  # Untuk hasil yang konsisten
beban = np.round(np.random.uniform(0, 10, 50), 1)
suhu = np.round(np.random.uniform(20, 100, 50), 1)

def hitung_rpm(beban, suhu):
    if beban <= 3 and suhu <= 40:
        return np.random.randint(700, 1000)  # Cepat
    elif beban >= 7 and suhu >= 70:
        return np.random.randint(0, 300)     # Lambat
    else:
        return np.random.randint(400, 700)   # Sedang

rpm = [hitung_rpm(b, s) for b, s in zip(beban, suhu)]

df = pd.DataFrame({
    'Beban (kg)': beban,
    'Suhu (°C)': suhu,
    'Kecepatan (RPM)': rpm
})

# Simpan ke CSV
df.to_csv('dataset_motor_fuzzy.csv', index=False)
print("Dataset berhasil dibuat! Cek file 'dataset_motor_fuzzy.csv'")