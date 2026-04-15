import matplotlib.pyplot as plt
import numpy as np


#Set x,y values
x = np.arange(1,13,1)
y = np.random.normal(500,50,12) 

fig=plt.figure(figsize=(10,12))
plt.title("Average prices per month")
plt.xlabel('Months')
plt.ylabel('Average monthly price')
plt.plot(x,y,color='b',marker='o',label='Average price')
plt.legend(loc='upper left')

plt.savefig('my_figure.png', dpi=100)
plt.show()
