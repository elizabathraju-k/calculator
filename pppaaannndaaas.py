# import pandas as pd
# data={
#     'Gender':['m','f','f','m','f','m','m'],
#     'Height':[172,171,169,173,170,175,178]
# }
# df_sample=pd.DataFrame(data)
# print(df_sample)
# f_filter=df_sample['Gender']=='f'
# print(df_sample[f_filter])
# m_filter=df_sample['Gender']=='m'
# print(df_sample[m_filter])
# f_avg=df_sample[f_filter]['Height'].mean()
# m_avg=df_sample[m_filter]['Height'].mean()
# print(f_avg,m_avg)
# df_output=pd.DataFrame({'Gender':['f','m'],'Height':
#     [f_avg,m_avg]})
# print(df_output)
# print(df_sample.groupby('Gender').mean())



# import pandas as pd
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings','kings','Kings','Kings','Riders','Royals','Royals','Riders'],
#     'Rank':[1,2,2,3,3,4,1,1,2,4,1,2],
#     'Year':[2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015,2017],
#     'Points':[876,789,863,673,741,812,756,788,694,701,804,690]}
# df=pd.DataFrame(ipl_data)
# print(df)

# import pandas as pd
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings','kings','Kings','Kings','Riders','Royals','Royals','Riders'],
#     'Rank':[1,2,2,3,3,4,1,1,2,4,1,2],
#     'Year':[2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015,2017],
#     'Points':[876,789,863,673,741,812,756,788,694,701,804,690]}
# df=pd.DataFrame(ipl_data)
# print(df.groupby('Team').groups)


# import pandas as pd
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings','kings','Kings','Kings','Riders','Royals','Royals','Riders'],
#     'Rank':[1,2,2,3,3,4,1,1,2,4,1,2],
#     'Year':[2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015,2017],
#     'Points':[876,789,863,673,741,812,756,788,694,701,804,690]}
# df=pd.DataFrame(ipl_data)
# print(df.groupby(['Team','Year']).groups)


# import pandas as pd
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings','kings','Kings','Kings','Riders','Royals','Royals','Riders'],
#     'Rank':[1,2,2,3,3,4,1,1,2,4,1,2],
#     'Year':[2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015,2017],
#     'Points':[876,789,863,673,741,812,756,788,694,701,804,690]}
# df=pd.DataFrame(ipl_data)
# grouped=df.groupby('Year')
# for year,group in grouped:
#     print(year)
#     print(group)

# import pandas as pd
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings','kings','Kings','Kings','Riders','Royals','Royals','Riders'],
#     'Rank':[1,2,2,3,3,4,1,1,2,4,1,2],
#     'Year':[2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015,2017],
#     'Points':[876,789,863,673,741,812,756,788,694,701,804,690]}
# df=pd.DataFrame(ipl_data)
# grouped=df.groupby('Year')
# print(grouped.get_group(2014))

# import pandas as pd
# import numpy as np
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings','kings','Kings','Kings','Riders','Royals','Royals','Riders'],
#     'Rank':[1,2,2,3,3,4,1,1,2,4,1,2],
#     'Year':[2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015,2017],
#     'Points':[876,789,863,673,741,812,756,788,694,701,804,690]}
# df=pd.DataFrame(ipl_data)
# grouped=df.groupby('Year')
# print(grouped['Points'].agg(np.median))


# import pandas as pd
# import numpy as np
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings','kings','Kings','Kings','Riders','Royals','Royals','Riders'],
#     'Rank':[1,2,2,3,3,4,1,1,2,4,1,2],
#     'Year':[2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015,2017],
#     'Points':[876,789,863,673,741,812,756,788,694,701,804,690]}
# df=pd.DataFrame(ipl_data)
# grouped=df.groupby('Team')
# print(grouped['Points'].agg([np.sum,np.mean,np.std]))


# import pandas as pd
# import numpy as np
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings','kings','Kings','Kings','Riders','Royals','Royals','Riders'],
#     'Rank':[1,2,2,3,3,4,1,1,2,4,1,2],
#     'Year':[2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015,2017],
#     'Points':[876,789,863,673,741,812,756,788,694,701,804,690]}
# df=pd.DataFrame(ipl_data)
# grouped=df.groupby('Team').agg(\
#     avg_Points=("Points","mean"),\
#     max_Points=("Points","max")\
# )
# print(grouped)


# import pandas as pd
# import numpy as np
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings','kings','Kings','Kings','Riders','Royals','Royals','Riders'],
#     'Rank':[1,2,2,3,3,4,1,1,2,4,1,2],
#     'Year':[2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015,2017],
#     'Points':[876,789,863,673,741,812,756,788,694,701,804,690]}
# df=pd.DataFrame(ipl_data)
# df1=df.groupby('Team',as_index=False).agg(\
# avg_points=("Points","mean")\
# ).sort_values(by="avg_points",ascending=False).head()
# print(df1)

# import pandas as pd
# import numpy as np
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings','kings','Kings','Kings','Riders','Royals','Royals','Riders'],
#     'Rank':[1,2,2,3,3,4,1,1,2,4,1,2],
#     'Year':[2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015,2017],
#     'Points':[876,789,863,673,741,812,756,788,694,701,804,690]}
# df=pd.DataFrame(ipl_data)
# df1=df.groupby('Team',as_index=False).agg(\
# avg_points=("Points","mean")\
# ).sort_values(by="avg_points",ascending=False).head()
# print(df1)
# import seaborn as sns
# import matplotlib.pyplot as plt
# sns.barplot(x='Team',y='avg_points',data=df1,palette='husl')
# plt.title('Average points by team')
# plt.show()

# import pandas as pd
# import numpy as np
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings','kings','Kings','Kings','Riders','Royals','Royals','Riders'],
#     'Rank':[1,2,2,3,3,4,1,1,2,4,1,2],
#     'Year':[2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015,2017],
#     'Points':[876,789,863,673,741,812,756,788,694,701,804,690]}
# df=pd.DataFrame(ipl_data)
# df1=df.groupby("Team",as_index=False).agg(\
#     unique_values=("Year","unique")
# )
# print(df1)

# import pandas as pd
# import numpy as np
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings','kings','Kings','Kings','Riders','Royals','Royals','Riders'],
#     'Rank':[1,2,2,3,3,4,1,1,2,4,1,2],
#     'Year':[2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015,2017],
#     'Points':[876,789,863,673,741,812,756,788,694,701,804,690]}
# df=pd.DataFrame(ipl_data)
# df1=df.groupby("Team",as_index=False).agg(\
#     unique_values=("Year","nunique")
# )
# print(df1)

# import pandas as pd
# import numpy as np
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings','kings','Kings','Kings','Riders','Royals','Royals','Riders'],
#     'Rank':[1,2,2,3,3,4,1,1,2,4,1,2],
#     'Year':[2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015,2017],
#     'Points':[876,789,863,673,741,812,756,788,694,701,804,690]}
# df=pd.DataFrame(ipl_data)
# df1=df.groupby("Team").agg(total_points_in_hundreds=(\
# "Points",lambda x: round(x.sum()/100,1)))
# print(df1)

# import pandas as pd
# import numpy as np
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings','kings','Kings','Kings','Riders','Royals','Royals','Riders'],
#     'Rank':[1,2,2,3,3,4,1,1,2,4,1,2],
#     'Year':[2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015,2017],
#     'Points':[876,789,863,673,741,812,756,788,694,701,804,690]}
# df=pd.DataFrame(ipl_data)
# df['NOrmalizedPoints']=\
# df.groupby('Team')['Points'].transform(\
# lambda x:(x-x.mean())/x.std())
# print(df)


# import pandas as pd
# import numpy as np
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings','kings','Kings','Kings','Riders','Royals','Royals','Riders'],
#     'Rank':[1,2,2,3,3,4,1,1,2,4,1,2],
#     'Year':[2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015,2017],
#     'Points':[876,789,863,673,741,812,756,788,694,701,804,690]}
# df=pd.DataFrame(ipl_data)
# def custom_transform(x):
#     return x-x.max()
# df['PointsDifferenceFromMax']=\
# df.groupby('Team')['Points'].transform(custom_transform)
# print('mean',df['Points'].max())
# print(df)

# import pandas as pd
# import numpy as np
# ipl_data={'Team':['Riders','Riders','Devils','Devils','Kings','kings','Kings','Kings','Riders','Royals','Royals','Riders'],
#     'Rank':[1,2,2,3,3,4,1,1,2,4,1,2],
#     'Year':[2014,2015,2014,2015,2014,2015,2016,2017,2016,2014,2015,2017],
#     'Points':[876,789,863,673,741,812,756,788,694,701,804,690]}
# df=pd.DataFrame(ipl_data)
# print(df.groupby('Team').filter(lambda x: len(x)>=3))

# import pandas as pd
# df=pd.read_excel('prjt\\sample_pivot.xlsx',parse_dates=['Date'])
# pivot=pd.pivot_table(\
#     data=df,\
#     index='Region',\
#     values='Sales',\
#     aggfunc='sum',\
# )
# print(pivot)


# import pandas as pd
# df=pd.read_excel('prjt\\sample_pivot.xlsx',parse_dates=['Date'])
# pivot=pd.pivot_table(\
#     data=df,\
#     index='Region',\
#     aggfunc={'Sales':'mean','Units':'sum'}\
# )
# print(pivot)

# import pandas as pd
# df=pd.read_excel('prjt\\sample_pivot.xlsx',parse_dates=['Date'])
# import numpy as np
# def mean_no_outliers(values):
#     no_outliers=values.quantile([0.1,0.9])
#     mean=np.mean(no_outliers)
#     return mean
# pivot=pd.pivot_table(\
#     data=df,\
#     index='Region',\
#     aggfunc=['mean',mean_no_outliers],\
#     values='Sales'\
# )
# print(pivot)


# import pandas as pd
# data={'Stock_Price':[100,120,140,160,180],\
#     'Earnings_Per_Share':[5,6,7,8,9]}
# df=pd.DataFrame(data)
# df['PE_Ratio']=df['Stock_Price']/df['Earnings_Per_Share']
# print(df)


# import pandas as pd
# data={'Weight':[60,70,80,90,100],
#       'Height':[1.60,1.70,1.75,1.80,1.85]}
# df=pd.DataFrame(data)
# df['BMI']=df['Weight']/(df['Height']**2)
# def bmi_category(bmi):
#     if bmi < 18.5:
#         return 'Underweight'
#     elif 18.5 <= bmi < 24.9:
#         return 'Normal weight'
#     elif 25 <= bmi < 29.9:
#         return 'Overweight'
#     else:
#         return 'Obese'
# df['BMI_Category']=df['BMI'].apply(bmi_category)
# print(df)

# import pandas as pd
# data={'timestamp':['2023-01-01 12:00:00',\
#         '2023-02-01 14:30:00','2023-03-01 16:45:00']}
# df=pd.DataFrame(data)
# df['timestamp']=pd.to_datetime(df['timestamp'])
# df['year']=df['timestamp'].dt.year
# df['month']=df['timestamp'].dt.month
# df['day']=df['timestamp'].dt.day
# df['hour']=df['timestamp'].dt.hour
# df['minute']=df['timestamp'].dt.minute
# df['weekday']=df['timestamp'].dt.weekday
# print(df)

# import pandas as pd
# data={'Product':['A','B','C','D','E'],\
#       'Price':[15,100,250,50,300]}
# df=pd.DataFrame(data)
# def price_range(price):
#     if price < 50:
#         return 'Cheap'
#     elif 50<=price<200:
#         return 'Medium'
#     else:
#         return 'Expensive'
# df['Price_Range']=df['Price'].apply(price_range)
# print(df)

# import numpy as np
# import pandas as pd
# data={'Value':[1,4,9,16,25]}
# df=pd.DataFrame(data)
# df['Log_Value']=np.log(df['Value'])
# df['Log_Value_safe']=np.log(df['Value']+1)
# print(df)


# import pandas as pd
# data={'Age':[12,35,45,23,67,89]}
# df=pd.DataFrame(data)
# bins=[0,18,35,55,100]
# labels=['0-18','19-35','36-55','56+']
# df['Age_Group']=pd.cut(df['Age'],bins=bins,labels=labels)
# print(df)


# import pandas as pd
# data={'Category':['A','B','A','C','B']}
# df=pd.DataFrame(data)
# df=pd.get_dummies(df,columns=['Category'])
# print(df)

# import pandas as pd
# data={'Category':['cat','dog','dog','cat','rabbit','rabbit']}
# df=pd.DataFrame(data)
# df['Category_Encoded']=pd.factorize(df['Category'])[0]
# print(df)


# import pandas as pd
# data={\
#     'Feature1':[1,3,5,7,9],\
#     'Feature2':[2,4,6,8,10]\
# }
# df=pd.DataFrame(data)
# df['Feature1_standardized']=(df['Feature1']-df['Feature1'].mean())/df['Feature1'].std()
# df['Feature2_standardized']=(df['Feature2']-df['Feature2'].mean())/df['Feature2'].std()

# print("Original DataFrame:\n",df[['Feature1','Feature2']])
# print("\nDataFrame with standardized 'Feature1':\n",df[['Feature1','Feature1_standardized','Feature2']])
# print("\nDataFrame with standardized 'Feature2':\n",df[['Feature2','Feature2_standardized','Feature1']])


# import pandas as pd
# data ={
#     'Feature1':[1,3,5,7,9],
#     'Feature2':[2,4,6,8,10]
# }
# df=pd.DataFrame(data)
# min_value=df['Feature1'].min()
# max_value=df['Feature2'].max()
# df['Feature1_normalized']=(df['Feature1']-min_value)/(max_value-min_value)
# print("Original DataFrame:\n", df[['Feature1','Feature2']])
# print("\nDataFrame with Normalized 'Feature1':\n",df[['Feature1', 'Feature1_normalized', 'Feature2']])

import numpy as np
import pandas as pd
data={'Value':[1,4,9,16,25]}
df=pd.DataFrame(data)
df['Log_Value']=np.log(df['Value'])
df['Log_Value_safe']=np.log(df['Value']+1)
print(df)