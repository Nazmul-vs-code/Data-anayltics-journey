import pandas as pd

df = pd.read_csv(r"C:\Users\Nazmul Huda\OneDrive\Desktop\Data analyst\python\Alex course\pandas\resources\Flavors.csv")

group = df.groupby('Base Flavor').mean(numeric_only=True)
counting_group_elements = df.groupby('Base Flavor').count()
min_group_elements = df.groupby('Base Flavor').min()
agg = df.groupby('Base Flavor').agg({'Flavor Rating' : ['min','max','sum']})

two_grouping = df.groupby(['Base Flavor', 'Liked']).mean(numeric_only=True)

described = df.groupby('Base Flavor').describe()

print(described)