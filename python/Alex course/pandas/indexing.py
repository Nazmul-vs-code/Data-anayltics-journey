import pandas as pd

df = pd.read_csv(r"C:\Users\Nazmul Huda\OneDrive\Desktop\Data analyst\python\Alex course\pandas\resources\world_population.csv", index_col="Country")

df.reset_index(inplace=True)         #restes index
df.set_index('Country', inplace=True)


Albania = df.loc['Albania']
Albania2 = df.iloc[1]


df.reset_index(inplace=True)         #restes index
df.set_index(['Continent', 'Country'], inplace=True)

pd.set_option('display.max.row', 255)
df.sort_index(inplace=True)

print(df)