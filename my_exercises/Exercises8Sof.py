import pandas as pd
import matplotlib.pyplot as plt

#myvar=pd.Series(mylist) <-- ejemplo de una lista hecha 2 columnas  0-2,1-8 etc
#myvar=pd.Series(mylist, index["a","b","c"] <-- cambiar los indeces 

#Exercise 1: 
# Give students in the example.csv file a bonus of 5 for all the courses. 
#Find a way to replace all the values that are now greater than 30 by 30.
# Save the new data to a file. 
# Make a plot with histograms for every course in the example file.
df= pd.read_csv('example.csv',index_col=0)
#+5
#df["course1"]=df["course1"]+5
#df["course2"]=df["course2"]+5
#df["course3"]=df["course3"]+5
#df["course4"]=df["course4"]+5
df=df+5
#replace all values greater than 30 by 30
#df= df.replace(13, 30)<- replace only for exact values 
#we can put a function
print(df)
#def grade(x):
#   if x>30:
#      return 30
#   else: 
#      return x
#df=df.map(grade)
df[df>30]=30
print(df)
#save in file 
df.to_csv('newexample.cvs')
# Make a plot with himstograms for every course in the example file.
df.hist()
#plt.show()

import pandas as pd
#Exercise 2: 
#Remove the row with the index 3
#which contains a quote in the model column.

df2= pd.read_csv('cars.csv',index_col=0)
df2=df2.drop(df2.index[2])
#df.index[]-filas, df.colunms[]-columnas
#df2= df2.replace
df2["Price"]=[8000, 6500, 7000, 6800, 7500, 7300, 7000, 9000, 6500]
l_mean=df2["Length"].mean()
l_med=df2["Price"].median()
#d[]selecciona una parte
#df3=df2[df2[df2.columns[3]] > 7000] -general condition
df3=df2[df2["Price"] > 7000]
df2= df2.sort_values(by='Price', ascending=False)
print(df2)
print('Mean: ', l_mean,'Median: ', l_med)
print(df3)
#%%
#Exercise 3: 
import numpy as np 
import pandas as pd
#Create a random matriz with NUMPY
m1=np.random.randint(1,100,size=(5,5))

#save file 
# fmt='%d' 
np.savetxt('m1.txt',m1, fmt='%d')
m2=np.loadtxt('m1.txt')
n_mean=np.mean(m2)
n_med=np.median(m2)
n_max=np.max(m2)
n_sum=np.sum(m2)
print(m2)
print(n_max,n_mean,n_sum,n_min)

#Now with PANDAS :)

mp=pd.read_csv('m1.txt',sep=r'\s+',header=None)
s=mp.stack() #al values together
print (s)
p_max=s.max()
p_mean=s.mean()
p_sum=s.sum()
p_min=s.min()
print(p_max,p_mean,p_sum,p_min)

