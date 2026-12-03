import pandas as pd

df = pd.read_csv(r"C:\Users\Nazmul Huda\OneDrive\Desktop\Data analyst\python\Alex course\pandas\resources\countries of the world.csv")

df2 = pd.read_excel(r"C:\Users\Nazmul Huda\OneDrive\Desktop\Data analyst\python\Alex course\pandas\resources\world_population_excel_workbook.xlsx" , sheet_name="Sheet1")

pd.set_option('display.max.rows', 234) # Spacify the rows ranges

# df2.info()
head = df2.head()
loc = df2.loc[224]

print(loc)