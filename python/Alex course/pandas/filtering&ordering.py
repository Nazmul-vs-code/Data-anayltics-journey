import pandas as pd
from sympy import false, true


df = pd.read_csv(r"C:\Users\Nazmul Huda\OneDrive\Desktop\Data analyst\python\Alex course\pandas\resources\world_population.csv")

rank = df[df['Rank'] < 10 ]

spacial_countries = ['Bangladesh', 'Brazil']

spacific_col = df[df['Country'].isin(spacial_countries)]
 
containing_special_col = df[df['Country'].str.contains('United')]  # Check if it contains and passes the value via the contains function


df2 = df.set_index('Country')
filtered = df2.filter( items= ['Continent', 'CCA3'])

Zimbabwe = df2.filter(items=['Zimbabwe'], axis=0)    #axis = 0 refers kinda rows and 1 col
united = df2.filter(like='United', axis=0)    #axis = 0 refers kinda rows and 1 col

ranks = df2[df2['Rank'] < 10 ].sort_values(by=['Rank', 'Country'], ascending=[False, True])

print(ranks)