import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(r"C:\Users\ashig\OneDrive\Documents\Network_Packet_logs.csv")
print(df)

# Histogram: Packet Count Distribution
plt.figure()
plt.hist(df['packet_count'], bins=20)
plt.title("Packet Count Distribution")
plt.xlabel("Packet Count")
plt.ylabel("Frequency")
plt.show()

# Scatter Plot: Duration vs Bytes Per Second
plt.figure()
plt.scatter(df['duration_seconds'], df['bytes_per_second'])
plt.title("Duration vs Bytes Per Second")
plt.xlabel("Duration (seconds)")
plt.ylabel("Bytes Per Second")
plt.show()

