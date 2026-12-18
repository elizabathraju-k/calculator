# import pandas as pd
# import numpy as np
# data={'Name':pd.Series(['Tom','James','Ricky','Vin',\
# 'Steve','Smith','Jack']),'Age':pd.Series([25,26,25,23,\
# 30,29,23]),'Rating':pd.Series([4.23,3.24,3.98,2.56,3.20,\
# 4.6,3.8])}
# df=pd.DataFrame(data)
# print("Our data series is : ")
# print(df)


# data={'Name':pd.Series(['Tom','James','Ricky','Vin',\
# 'Steve','Smith','Jack']),
#     'Age':pd.Series([25,26,25,23,30,29,23]),\
#     'Rating':pd.Series([4.23,3.24,3.98,2.56,3.20,\
#         4.6,3.8])}
# df=pd.DataFrame(data)
# print("The transpose of the data series is: ")
# print(df.T)


# data={'Name':pd.Series(['Tom','James','Ricky','Vin',\
# 'Steve','Smith','Jack']),
#     'Age':pd.Series([25,26,25,23,30,29,23]),\
#     'Rating':pd.Series([4.23,3.24,3.98,2.56,3.20,4.6,3.8])}
# df=pd.DataFrame(data)
# print("Row axis labels and column axis labels are :")
# print(df.axes)


# data={'Name':pd.Series(['Tom','James','Ricky','Vin',\
# 'Steve','Smith','Jack']),
#     'Age':pd.Series([25,26,25,23,30,29,23]),\
#     'Rating':pd.Series([4.23,3.24,3.98,2.56,3.20,4.6,3.8])}
# df=pd.DataFrame(data)
# print("Row axis labels and column axis labels are :")
# print(df.dtypes)


# d={'Name':pd.Series(['Tom','James','Ricky',\
#     'Vin','Steve','Smith','Jack']),
#     'Age':pd.Series([25,26,25,23,30,29,23]),\
#     'Rating':pd.Series([4.23,3.24,3.98,2.56,\
#     3.20,4.6,3.8])}
# df=pd.DataFrame(d)
# print("Is the object empty?")
# print(df.empty)

# data={'Name':pd.Series(['Tom','James','Ricky','Vin',\
#     'Steve','Smith','Jack']),
#     'Age':pd.Series([25,26,25,23,30,29,23]),\
#     'Rating':pd.Series([4.23,3.24,3.98,2.56,3.20,\
#     4.6,3.8])}
# df=pd.DataFrame(data)
# print("Our object is :")
# print(df)
# print("The dimension of the object is :")
# print(df.ndim)



# import pandas as pd
# data={'one':pd.Series([1,2,3],index=['a','b','c']),\
#       'two':pd.Series([1,2,3,4],index=['a','b','c','d'])}
# df=pd.DataFrame(data)
# print(df.loc['b'])
# print(df)
# print(df.iloc[2])
# print(df)
# print(df[2:4])

import pandas as pd
from sklearn.datasets import load_iris
iris=load_iris()
df=pd.DataFrame(iris.data, columns=iris.feature_names)
df['species']=iris.target
print("First few rows of the Iris dataset:")
print(df.head())
print("\nUsing loc:")
print(df.loc[2,'species'])
print(df.loc[1:3,['sepal length(cm)','species']])
print("\nUsing iloc:")
print(df.iloc[2,1])
print(df.iloc[0:4,[0,1]])