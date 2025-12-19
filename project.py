import pandas as pd
import matplotlib.pyplot as plt
file_path = r"C:\Users\DELL\python project\baggya50.xlsx"
df = pd.read_excel(file_path)
x = df.iloc[:, 0]
y = df.iloc[:, 1]
plt.figure(figsize=(10, 8))
plt.subplot(2, 2, 1)
plt.plot(x, y)
plt.title("Line Graph")
plt.xlabel("X")
plt.ylabel("Y")
plt.subplot(2, 2, 2)
plt.scatter(x, y, color='red')
plt.title("Scatter Plot")
plt.xlabel("X")
plt.ylabel("Y")
plt.subplot(2, 2, 3)
plt.plot(x, y, 'g--')
plt.title("Dashed Line Graph")
plt.xlabel("X")
plt.ylabel("Y")
plt.subplot(2, 2, 4)
plt.bar(x, y)
plt.title("Bar Graph")
plt.xlabel("X")
plt.ylabel("Y")
plt.tight_layout()
plt.show()

