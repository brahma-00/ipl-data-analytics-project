import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("ipl_data.csv")

print(df.head())

# Winning team count
wins = df['Winner'].value_counts()

print("\nMatch Wins:")
print(wins)

# Plot chart
wins.plot(kind='bar')

plt.title("IPL Team Wins")
plt.xlabel("Teams")
plt.ylabel("Wins")

plt.show()