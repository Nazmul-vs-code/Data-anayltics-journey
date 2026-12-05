import pandas as pd
import numpy as np

import matplotlib.pyplot as plt

df = pd.read_csv(r'C:\Users\Nazmul Huda\OneDrive\Desktop\Data analyst\python\Alex course\pandas\resources\Ice Cream Ratings.csv');

Ind_date = df.set_index('Date')
# visual = df.plot(subplots=True)
# visual = df.plot(kind='bar', subplots=True)
# visual = df.plot(kind='line')
# visual = df.plot(kind='box')
# visual = df.plot(kind='line', title='Ice cream race')
# visual = df.plot(kind='line', title='Ice cream race',xlabel='Dayly Ratings', ylabel='Ratings')

# visual = df.plot(kind='bar', stacked=True)
# visual = df['Flavor Rating'].plot(kind='bar', stacked=True)  #only takes specific column

# visual = df.plot(kind='bar', stacked=True)
# visual = df.plot.area()  # area chart

# visual = df.plot(kind='pie', y='Flavor Rating')  # 
visual = df.plot(kind='pie', y='Flavor Rating')  # 


plt.show()

# print(visual)