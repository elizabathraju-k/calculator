# import seaborn as sns
# print(sns.get_dataset_names())
# df=sns.load_dataset('car_crashes')
# print(df.head())

# import seaborn as sns
# from matplotlib import pyplot as plt 
# df=sns.load_dataset('car_crashes')
# plt.scatter(df.speeding,df.alcohol)
# plt.show()

# import seaborn as sns
# import matplotlib.pyplot as plt 
# dataset=sns.load_dataset('iris')
# sns.set_style("darkgrid")
# sns.lineplot(x="sepal_length",y="sepal_width",data=dataset)
# plt.show()

# import seaborn as sns
# import matplotlib.pyplot as plt 
# data=sns.load_dataset('iris')
# sns.lineplot(x="sepal_length",y="sepal_width",data=data)
# plt.title('Title using Matplotlib')
# plt.show()

# import seaborn as sns
# import matplotlib.pyplot as plt
# dataset=sns.load_dataset("iris")
# sns.lineplot(x="sepal_length",y="sepal_width",data=dataset)
# plt.xlim(5)
# plt.show()

# import seaborn as sns
# import matplotlib.pyplot as plt
# data=sns.load_dataset("iris")
# with sns.axes_style('darkgrid'):
#     plt.subplot(211)
#     sns.lineplot(x="sepal_length",y="sepal_width",data=data)
# plt.subplot(212)
# sns.lineplot(x="sepal_length",y="sepal_width",data=data)
# plt.show()

# import seaborn as sns
# import matplotlib.pyplot as plt
# data=sns.load_dataset("iris")
# with sns.axes_style('darkgrid'):
#     plt.subplot(211)
#     sns.lineplot(x="sepal_length",y="sepal_width",data=data)
# plt.subplot(212)
# plt.tight_layout()
# sns.lineplot(x="sepal_length",y="sepal_width",data=data)
# plt.show()


# import seaborn as sns
# import matplotlib.pyplot as plt
# data=sns.load_dataset("iris")
# plot1=sns.FacetGrid(data,col="species")
# plot1.map(plt.plot,"sepal_width")
# plt.show()

# import seaborn as sns
# import matplotlib.pyplot as plt
# data=sns.load_dataset("iris")
# sns.scatterplot(x='sepal_length',y='sepal_width',data=data)
# plt.show()

# import seaborn as sns
# import matplotlib.pyplot as plt
# dataset=sns.load_dataset("iris")
# sns.lineplot(x='sepal_length',y='species',data=dataset)
# plt.show()

# import seaborn as sns
# import matplotlib.pyplot as plt
# dataset=sns.load_dataset("iris")
# sns.barplot(x='species',y='sepal_length',data=dataset)
# plt.show()


# import seaborn as sns
# import matplotlib.pyplot as plt
# dataset=sns.load_dataset("penguins")
# print(dataset.head(2))
# sns.catplot(
#     data=dataset,
#     kind="bar",
#     x="species",
#     y="body_mass_g",
#     hue="sex",
#     palette={"Male":"#5DA5DA","Female":"#FAA43A"}
# )
# plt.title("Average Body Mass of Penguin Species by Gender",fontweight="bold")
# plt.grid(axis='y')
# plt.show()

# import seaborn as sns
# import matplotlib.pyplot as plt
# dataset=sns.load_dataset("iris")
# sns.countplot(x='species',data=dataset)
# plt.show()

# import seaborn as sns
# import matplotlib.pyplot as plt
# data=sns.load_dataset("iris")
# sns.boxplot(x='species',y='sepal_width',data=data)
# plt.show()


# import seaborn as sns
# import matplotlib.pyplot as plt
# dataset=sns.load_dataset("iris")
# sns.violinplot(x='species',y='sepal_width',data=dataset)
# plt.show()


# import seaborn as sns
# import matplotlib.pyplot as plt
# dataset=sns.load_dataset("iris")
# sns.histplot(dataset['sepal_width'])
# plt.show()

import seaborn as sns
import matplotlib.pyplot as plt
dataset=sns.load_dataset("tips")
numeric_data=dataset.select_dtypes(include=['float64','int64'])
tc=numeric_data.corr()
sns.heatmap(tc,annot=True,cmap='plasma',linecolor='black',linewidths=1)
plt.show()