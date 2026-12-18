import matplotlib.pyplot as plt
import pandas as pd
import numpy as np 
df=pd.read_csv('Multiple_Linear_Regression_50_CompList.csv')
print(df)
x=df.iloc[:,:-1].values
y=df.iloc[:,4].values

# ========= LABEL ENCODING ===============
from sklearn.preprocessing import LabelEncoder
labelencoder_x= LabelEncoder()
x[:, 3]= labelencoder_x.fit_transform(x[:,3])
print(x)


# ======== ONE HOT ENCODING ===============
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
ct = ColumnTransformer([("hehe", OneHotEncoder(), [3])])
x=ct.fit_transform(x)
x =x[:, 1:] 
print(x)

from sklearn.model_selection import train_test_split
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=0)
from sklearn.linear_model import LinearRegression
regressor=LinearRegression()
regressor.fit(x_train,y_train)
y_pred=regressor.predict(x_test)


from sklearn import metrics
print('Mean Absolute Error:',metrics.mean_absolute_error(y_test, y_pred))
print('Mean Squared Error:',metrics.mean_squared_error(y_test, y_pred))
print("Mean:",df.iloc[:,-1].mean())
print('Root Mean Squared Error:',np.sqrt(metrics.mean_squared_error(y_test, y_pred)))

from sklearn.metrics import r2_score
score=r2_score(y_test,y_pred)
print("r2 socre is ",score*100,"%")
k_test=[[1.0,0.0,142107.34,91391.77,366168.42]]
y_p=regressor.predict(k_test)
print(y_p)