# zomato data analysis project

import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt 
import seaborn as sns 

var = pd.read_csv('Zomato data .csv')
print(var)

# convert the data type of column - rate 

var['rate'] = var['rate'].str.split('/').str[0].astype(float)
print(var.head())

var.info()
print(var.head())

sns.countplot(x=var['listed_in(type)'])
plt.xlabel("type of resturant")
plt.show()

grouped_data = var.groupby('listed_in(type)')['votes'].sum()
result = pd.DataFrame({'votes': grouped_data})
plt.plot(result, c = 'green' ,marker = 'o')
plt.xlabel("Type of restaurant" , c = 'red', size = 10)
plt.ylabel('votes' , c= 'red' , size = 10 )
plt.show()

# conclusion - Dinning resturants has recived max votes


plt.hist(var['rate'],bins=5)
plt.title('ratings distribution')
plt.show()

# conclution - the majority resturants received ratings from 3.5 to 4



