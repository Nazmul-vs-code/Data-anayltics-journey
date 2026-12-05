import pandas as pd 
import seaborn as sns
import matplotlib.pyplot as plt


df = pd.read_csv(r"C:\Users\Nazmul Huda\OneDrive\Desktop\Data analyst\python\Alex course\pandas\resources\world_population.csv")

# inf = df.info()
# described = df.describe()
# nullCount = df.isnull().sum()
# uniqueValues = df.nunique()

# sortBy2022 = df.sort_values(by='2022 Population', ascending=False).head(10)

corrilation = df.corr(numeric_only=True)

sns.heatmap(corrilation, annot=True)
plt.show()

# print(corrilation)