# # import numpy as np
# # a=np.array([[1,2],[3,4]])
# # print('First array: ')
# # print(a)
# # b=np.array([[5,6],[7,8]])
# # print('Second array: ')
# # print(b)
# # print('Joining the two arrays along axis 0: ')
# # print(np.concatenate((a,b)))
# # print('Joining the two arrays along axis 1: ')
# # print(np.concatenate((a,b),axis=1))

# # a=np.array([[1,2],[3,4]])
# # print('First array: ')
# # print(a)
# # b=np.array([[5,6],[7,8]])
# # print('Second array: ')
# # print(b)
# # print('Horizontal stacking: ')
# # c=np.hstack((a,b))
# # print(c)

# # a=np.array([[1,2],[3,4]])
# # print('First array: ')
# # print(a)
# # b=np.array([[5,6],[7,8]])
# # print('Second array: ')
# # print(b)
# # print('Vertical stacking: ')
# # c=np.vstack((a,b))
# # print(c)

# # a=np.array([[1,2,3],[4,5,6]])
# # print(a)
# # b=a.reshape(3,2)
# # print(b)

# # a=np.arange(8).reshape(2,4)
# # print('The original array is: ')
# # print(a)

# # print('The flattened array is: ')
# # print(a.flatten())
# # print('The flattened array in F-style ordering: ')
# # print(a.flatten(order='F'))

# # arr=np.array([[1,2],[3,4],[5,6]])
# # print('First array: ')
# # print(arr)
# # print('Axis parameter not passed. The input array is flattened before insertion. ')
# # print(np.insert(arr,3,[11,12]))

# # print('Axis paramter passed. The values array is broadcast to match input array.')
# # print('Broadcast along axis 0: ')
# # print(np.insert(arr,1))
# # a=np.arange(12).reshape(3,4)
# # print('First array:')
# # print(a)
# # print('First array:')
# # print(a)
# # print('Array flattened before delete operation as axis not used: ')
# # print(np.delete(a,5))
# # print('Column 1 deleted: ')
# # print(np.delete(a,1,axis=1))

# # a=np.array([5,2,6,2,7,5,6,8,2,9])
# # print('First array: ')
# # print(a)
# # print('\n')
# # print('Unique values of first array: ')
# # u=np.unique(a)
# # print(u)
# # print('\n')
# # print('Unique array and Indices array: ')
# # u,indices=np.unique(a, return_index=True)
# # print(indices)
# # print('\n')
# # print('Return the count of repetitions of unique elements: ')
# # u,indices=np.unique(a,return_counts=True)
# # print(u)
# # print(indices)

# # print('Concatenate two strings: ')
# # print(np.char.add(['hello'],['xyz']))
# # print('\n')
# # print('Concatenate example: ')
# # print(np.char.add(['hello',' hi'],['abc',' xyz']))

# # a=np.array([[3,7,5],[8,4,3],[2,4,9]])
# # print('Our array is: ')
# # print(a)
# # print('\n')

# # print('Applying amin() function: ')
# # print(np.amin(a, 1))
# # print('\n')

# # print('Applying amin() function again: ')
# # print(np.amin(a, 0))
# # print('\n')

# # print('Applying amax() function: ')
# # print(np.amax(a))
# # print('\n')

# # print('Applying amax() function again: ')
# # print(np.amax(a, axis=0))

# # print('Applying ptp() function: ')
# # print(np.ptp(a))
# # print('\n')

# # print('Applying ptp() function along axis 1: ')
# # print(np.ptp(a,axis=1))
# # print('\n')

# # print('Applying ptp() function along axis 0: ')
# # print(np.ptp(a, axis=0))


# # a=np.array([[3,7,5],[8,4,3],[2,4,9]])
# # print('Our array is: ')
# # print(a)
# # print('Applying sort() function: ')
# # print(np.sort(a))

# # print('Sort along axis 0: ')
# # print(np.sort(a, axis=0))

# # dt=np.dtype([('name','S10'),('age', int)])
# # a=np.array([("raju",21),("anil",25),("ravi",17),("amar",27)],dtype=dt)
# # print('Our array is: ')
# # print(a)

# # print('Order by name: ')
# # print(np.sort(a,order="name"))

# # a=np.array([[3,7,5],[8,4,3],[2,4,9]])
# # print('Our array is: ')
# # print(a)
# # print('\n')
# # print('Applying argmax() function: ')
# # print(np.argmax(a))
# # print('\n')


# # print('Index of maximum number in flattened array')
# # print(a.flatten())
# # print('\n')


# # print('Array containing indices of maximum along axis 0: ')
# # maxindex=np.argmax(a,axis=0)
# # print(maxindex)
# # print('\n')

# # print('Array containing indices of maximum along axis 1: ')
# # maxindex=np.argmax(a,axis=1)
# # print(maxindex)
# # print('\n')

# # print('Array argmin() function:')
# # minindex=np.argmin(a)
# # print(minindex)
# # print('\n')

# # print('Flattened array along axis 0:')
# # minindex=np.argmin(a,axis=0)
# # print(minindex)
# # print('\n')

# # print('Flattened array along axis 1:')
# # minindex=np.argmin(a,axis=1)
# # print(minindex)


# # print('Applying nonzero() function:')
# # print(np.nonzero(a))

# # x=np.arange(9.).reshape(3,3)
# # print('Our array is: ')
# # print(x)

# # print('Indices of elements > 3')
# # y=np.where(x>3)
# # print(y)

# # print('Use these indices to get elements satisfying the condition')
# # print(x[y])
# # import numpy as np
# # print(np.matlib.zeros((2,2)))

# # print(np.matlib.ones((2,2)))

# # print(np.matlib.identity(5,dtype=float))

# # print(np.matlib.rand(3,3))

# # a=np.array([[1,2],[3,4]])
# # b=np.array([[11,12],[13,14]])
# # print("Array a")
# # print(a)
# # print("Array b")
# # print(b)
# # print("Dot product")
# # print(np.dot(a,b))

# # print("V dot product:")
# # print(np.vdot(a,b))

# # print(np.inner(np.array([1,2,3]),np.array([0,1,0])))
# # import numpy as np
# # a=[[1,0],[0,1]]
# # b=[[4,1],[2,2]]
# # print("Matrix a")
# # print(a)
# # print("Matrix b")
# # print(b)
# # print("Result:")
# # print(np.matmul(a,b))

# # a=np.array([[1,2],[3,4]])
# # print(np.linalg.det(a))
# import numpy as np
# A=np.array([[3,4,5],[1,2,3],[2,4,5]])
# B=np.array([9,8,7])
# print("Array A is: \n",A)
# print("Array B is: \n",B)
# ans=np.linalg.solve(A, B)
# print("Answer of the equation is :\n",ans)
# print(np.allclose(np.dot(A,ans),B))

# x=np.array([[1,2],[3,4]])
# y=np.linalg.inv(x)
# print(x)
# print(y)
# print(np.dot(x,y))
# import matplotlib.pyplot as plt
# # print(matplotlib.__version__)
# import numpy as np
# xpoints=np.array([0,6])
# ypoints=np.array([0,250])
# plt.plot(xpoints,ypoints)
# plt.show()

# xpoints=np.array([1,2,6,8])
# ypoints=np.array([3,8,1,10])
# plt.plot(xpoints,ypoints)
# plt.show()

# ypoints=np.array([3,8,1,10,5,7])
# plt.plot(ypoints)
# plt.show()

# ypoints=np.array([3,8,1,10])
# plt.plot(ypoints,marker='o')
# plt.show()


# ypoints=np.array([3,8,1,10])
# plt.plot(ypoints,marker='*')
# plt.show()

# ypoints=np.array([3,8,1,10])
# plt.plot(ypoints,linestyle='dotted')
# plt.show()


# ypoints=np.array([3,8,1,10])
# plt.plot(ypoints,ls=':')
# plt.show()


# ypoints=np.array([3,8,1,10])
# plt.plot(ypoints,color='r')
# plt.show()

# x=np.array([80,85,90,95,100,105,110,115,120,125])
# y=np.array([240,250,260,270,280,290,300,310,320,330])
# plt.plot(x,y)
# font1={'family':'serif','color':'blue','size':20}
# font2={'family':'serif','color':'darkred','size':15}
# plt.title("Sports Watch Data",fontdict=font1,loc='left')
# plt.xlabel("Average Pulse",fontdict=font2)
# plt.ylabel("Calorie Burnage",fontdict=font2)
# plt.grid(color='green',linestyle='--',linewidth=0.5)
# plt.show()


# import matplotlib.pyplot as plt
# import numpy as np
# x=np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
# y=np.array([99,86,87,88,111,86,103,87,94,78,77,85,86])
# plt.scatter(x,y)
# plt.show()

# x=np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
# y=np.array([99,86,87,88,111,86,103,87,94,78,77,85,86])
# colors=np.array([0,10,20,30,40,45,50,55,60,70,80,90,100])
# plt.scatter(x,y,c=colors,cmap='viridis')
# plt.colorbar()
# plt.show()
# plt.scatter(x,y,color='hotpink')
# plt.show()
# x=np.array([2,2,8,1,15,8,12,9,7,3,11,4,7,14,12])
# y=np.array([100,105,84,105,90,99,90,95,94,100,79,112,91,80,85])
# # plt.scatter(x,y,color='#88c999')
# plt.show()

# x=np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
# y=np.array([99,86,87,88,111,86,103,87,94,78,77,85,86])
# # plt.scatter(x,y,s=70)
# # plt.show()

# x=np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
# y=np.array([99,86,87,88,111,86,103,87,94,78,77,85,86])
# sizes=np.array([20,50,100,200,500,1000,60,90,10,300,600,800,75])
# plt.scatter(x,y,s=sizes,alpha=0.5)
# plt.show()

# import matplotlib.pyplot as plt
# import numpy as np
# x=np.array(["A","B","C","D"])
# y=np.array([3,8,1,10])
# plt.barh(x,y)
# plt.show()

# import matplotlib.pyplot as plt
# import numpy as np
# x=np.array(["A","B","C","D"])
# y=np.array([3,8,1,10])
# plt.barh(x,y,height=0.1)
# plt.show()

# import matplotlib.pyplot as plt
# categories=['Apples','Bananas','Cherries','Dates']
# values=[25,40,30,10]
# colors=['red','yellow','pink','brown']
# plt.bar(categories,values,color=colors)
# plt.xlabel('Fruit Type')
# plt.ylabel('Quantity Sold')
# plt.title('Fruits Sales Chart')
# plt.show()

# import matplotlib.pyplot as plt
# years=[2017,2018,2019,2020,2021,2022,2023,2024]
# mpg=[17.7,21.2,18.7,17.1,22.7,20.3,21.6,23.4]
# plt.bar(years,mpg)
# for i in range(len(mpg)):
#     plt.text(years[i],mpg[i]+0.5,str(mpg[i]),ha='center',fontsize=10,fontweight='bold')
# plt.xlabel('Year of Car Release',fontsize=12)
# plt.ylabel('Average Miles per Gallon(mpg)',fontsize=12)
# plt.title('Average MPG in Cars[2017-2023]',fontsize=4)
# plt.xticks(years,rotation=45)
# plt.show()