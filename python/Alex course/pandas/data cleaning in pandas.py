from operator import index

import pandas as pd

df = pd.read_excel(r"C:\Users\Nazmul Huda\OneDrive\Desktop\Data analyst\python\Alex course\pandas\resources\Customer Call List.xlsx")

# 1. -----------------> Remove duplicate
df = df.drop_duplicates()

# 2. -----------------> Remove unusual column
df = df.drop(columns='Not_Useful_Column')

# 3. -----------------> Strip / clean / remove unusual charecters from the column

df['Last_Name'] = df['Last_Name'].str.strip("/._")   # Removes  /._ type charecters

# 4. -----------------> Standerdizing the phone numbers

df['Phone_Number'] = df['Phone_Number'].str.replace(r'[^a-zA-Z0-9]', '', regex=True)

# df['Phone_Number'] = df['Phone_Number'].astype(str)       # smartest way to convert into str
df['Phone_Number'] = df['Phone_Number'].apply(lambda x : str(x))  # converted to string

df['Phone_Number'] = df['Phone_Number'].apply(lambda x: x[0:3] + '-' + x[3:6] + '-' + x[6:10] )   # Puts - between given ranges

df['Phone_Number'] = df['Phone_Number'].str.replace(r'[^0-9]', '', regex=True)   # Removes all the thing that is not number


# 5. -----------------> Standerdizing address

df[['Streat_Address', 'State', 'Zip_code']] = df['Address'].astype(str).str.split(',', n=2, expand=True)


# 6. -----------------> Standerdizing Paying Customer
# replace yes and no with y and n
df['Paying Customer'] = df['Paying Customer'].str.replace('No', 'N')    
df['Paying Customer'] = df['Paying Customer'].str.replace('Yes', 'Y')

#rereplace y and n with Yes and no
df['Paying Customer'] = df['Paying Customer'].str.replace('N', 'No')    
df['Paying Customer'] = df['Paying Customer'].str.replace('Y', 'Yes')


# replace yes and no with y and n
df['Do_Not_Contact'] = df['Do_Not_Contact'].str.replace('No', 'N')    
df['Do_Not_Contact'] = df['Do_Not_Contact'].str.replace('Yes', 'Y')

#rereplace y and n with Yes and no
df['Do_Not_Contact'] = df['Do_Not_Contact'].str.replace('N', 'No')    
df['Do_Not_Contact'] = df['Do_Not_Contact'].str.replace('Y', 'Yes')



# 7. -----------------> Remove nan and n/a

df = df.replace('N/a', '')
df = df.fillna('')   # to remove NaN

# 8. -----------------> Remove the contuct who don't allow

# for x in df.index
for x in df.index : 
    if df.loc[x, 'Do_Not_Contact' ] == 'Yes':
        df.drop(x, inplace=True)

# 9. -----------------> Remove the row with blank numbers

# for x in df.index
for x in df.index : 
    if df.loc[x, 'Phone_Number' ] == '':
        df.drop(x, inplace=True)


# 10. -----------------> Reset the index
df = df.reset_index(drop=True)

print(df)