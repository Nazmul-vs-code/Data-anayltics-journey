import pandas as pd

df1 = pd.read_csv(r"C:\Users\Nazmul Huda\OneDrive\Desktop\Data analyst\python\Alex course\pandas\resources\LOTR.csv")


df2 = pd.read_csv(r"C:\Users\Nazmul Huda\OneDrive\Desktop\Data analyst\python\Alex course\pandas\resources\LOTR 2.csv")


marged_inner = df1.merge(df2, how='inner', on='FellowshipID')
marged_outer = df1.merge(df2, how='outer')
marged_left = df1.merge(df2, how='left')

# Join part

join_inner = df1.join(df2, on='FellowshipID', how='outer', lsuffix='_Left', rsuffix='_Right')



# Concatinations

concatinate = pd.concat([df1, df2], join='inner', axis=1)

print(concatinate)