# import pandas as pd
# df=pd.DataFrame({"A":[2,3],"B":[4,5],"C":[6,7]})
# print('Original Dataframe')
# print(df)
# def foo(row):
#     return row["B"]+row["C"]
# df["D"]=df.apply(foo,axis=1)
# print('Modified Dataframe')
# print(df)


# import pandas as pd
# df=pd.DataFrame({"A":[2,3],"B":[4,5],"C":[6,7]})
# print('Original Dataframe')
# print(df)
# def foo(row):
#     return(row*2)
# df["D"]=df["A"].apply(foo)
# print('Modified Dataframe')
# print(df)

# import pandas as pd
# df=pd.DataFrame({"A":[2,3],"B":[4,5],"C":[6,7]})
# print('Original DataFrame')
# print(df)
# df["D"]=df.apply(lambda row: row["B"]+row["C"],axis=1)
# print('Modified DataFrame')
# print(df)


# import pandas as pd
# df=pd.DataFrame({"A":[2,3],"B":[4,5],"C":[6,7]})
# print('Original Dataframe')
# print(df)
# df["D"]=df["A"].apply(lambda row: row*2)
# print('Modified DataFrame')
# print(df)

# import pandas as pd
# df=pd.read_csv('prjt\\data.csv')
# print(df.head())
# print(df.head(10))

# import pandas as pd
# df=pd.read_json('prjt\\data.json')
# print(df.head())

# import pandas as pd
# df=pd.read_excel('prjt\\file_example_XLS_50.xls',sheet_name='Sheet1')
# print(df.head())

# import pandas as pd
# df=pd.read_excel('prjt\\excel_data.xlsx',engine='openpyxl')
# print(df.head())

# import mysql.connector
# mydb=mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="root",
#     database="world"
# )
# import pandas as pd
# query="select * from city limit 5"
# df1=pd.read_sql(query,mydb)
# df2=pd[['ID','Name','CountryCode','District']]
# print('Original Data')
# print(df1)
# print('Data with column filtered')
# print(df2)


# import pandas as pd
# df=pd.read_csv('prjt\\dirtydata.csv')
# print(df.head(10))


# import pandas as pd
# df=pd.read_csv('prjt\\dirtydata.csv')
# print(df.head())

# import pandas as pd
# df=pd.read_csv('prjt\\dirtydata.csv')
# print(df.tail())


# import pandas as pd
# df=pd.read_csv('prjt\\dirtydata.csv')
# print(df.to_string())


# import pandas as pd
# df=pd.read_csv('prjt\\dirtydata.csv')
# print(df.isnull().sum())
# print(df.isnull().sum().sum())

# import pandas as pd
# df=pd.read_csv('prjt\\dirtydata.csv')
# new_df=df.dropna()
# print(new_df.to_string())

# import pandas as pd
# df=pd.read_csv('prjt\\dirtydata.csv')
# df.dropna(inplace=True)
# print(df.to_string())

# import pandas as pd
# df=pd.read_csv('prjt\\dirtydata.csv')
# df.fillna(130,inplace=True)
# print(df.to_string())

# import pandas as pd
# df=pd.read_csv('prjt\\dirtydata.csv')
# df["Calories"].fillna(130,inplace=True)
# print(df.to_string())

# import pandas as pd
# df=pd.read_csv('prjt\\dirtydata.csv')
# x=df["Calories"].mean()
# df["Calories"].fillna(x,inplace=True)
# print(df.to_string())

# import pandas as pd
# df=pd.read_csv('prjt\\dirtydata.csv')
# x=df["Calories"].median()
# df["Calories"].fillna(x,inplace=True)
# print(df.to_string())

# import pandas as pd
# df=pd.read_csv('prjt\\dirtydata.csv')
# x=df["Calories"].mode()[0]
# df["Calories"].fillna(x,inplace=True)
# print(df.to_string())


# import pandas as pd
# df=pd.read_csv(r'prjt\dirtydata.csv')
# print(df['Date'].dtype)
# df['Date']=pd.to_datetime(df['Date'])
# print(df['Date'].dtype)
# print(df.to_string())

# import pandas as pd
# df=pd.read_csv(r'prjt\dirtydata.csv')
# df.loc[7,'Duration']=45
# print(df.to_string())

# import pandas as pd
# df=pd.read_csv(r'prjt\dirtydata.csv')
# for x in df.index:
#     if df.loc[x,"Duration"]>120:
#         df.loc[x,"Duration"]=120
# print(df)


# import pandas as pd
# df=pd.read_csv(r'prjt\dirtydata.csv')
# for x in df.index:
#     if df.loc[x,"Duration"]>120:
#         df.drop(x,inplace=True)
# print(df)

# import pandas as pd
# df=pd.read_csv(r'prjt\dirtydata.csv')
# print(df.duplicated().sum())

# import pandas as pd
# df=pd.read_csv(r'prjt\dirtydata.csv')
# df.drop_duplicates(inplace=True)
# print(df.to_string)

import pandas as pd
import numpy as np
df1=pd.DataFrame(np.random.randn(6,3),\
    columns=['col1','col2','col3'])
print(df1)
print("After renaming the rows and columns:")
df2=df1.rename(columns={'col1':'c1','col2':'c2'},\
    index={0:'apple',1:'banana',2:'durian'})
print(df2)


import pandas as pd
import numpy as np
df1=pd.DataFrame(np.random.randn(6,3),columns=['A1','B2','C3'])
print(df1)
df1.columns=df1.columns.str.replace(r'\d+','',regex=True)
print(df1)