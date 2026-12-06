from xml.etree.ElementInclude import include

import pandas as pd 
import seaborn as sns
import matplotlib.pyplot as plt
from sympy import plot


df = pd.read_csv(r"C:\Users\Nazmul Huda\OneDrive\Desktop\Data analyst\python\Alex course\pandas\resources\world_population.csv")



# inf = df.info()
# described = df.describe()
# nullCount = df.isnull().sum()
# uniqueValues = df.nunique()

# sortBy2022 = df.sort_values(by='2022 Population', ascending=False).head(10)

# corrilation = df.corr(numeric_only=True)

# sns.heatmap(corrilation, annot=True)
# plt.show()


df2 = df.groupby('Continent')[df.columns[5:13][::-1]].mean(numeric_only=True).sort_values('2022 Population', ascending=False)

Oceania = df[df['Continent'].str.contains('Oceania')]

df3 = df2.transpose()    #it makes the row indexes into columns—and simultaneously turns the original column headers into row indexes.

# Visualize df2
# df3.plot()

# df3.boxplot()
# plt.show()

data = df.select_dtypes(include='float')

print(data)