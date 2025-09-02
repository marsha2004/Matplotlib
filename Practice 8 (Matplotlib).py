import matplotlib.pyplot as plt
import numpy as np

x=np.arange(0,51)
y=np.sin(x)

'''
#scatter plot
plt.scatter(x,y,c='g',linewidths=5)
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Scatter plot")
plt.show()


#normal plot 
plt.plot(x,y,c='b',linestyle='solid',linewidth=5,markersize=5)
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Normal plot")
plt.legend("this is the legend")
plt.show()


#subplot
# plot 1
x1=np.arange(0,5*np.pi)
y1=np.sin(x1)

plt.subplot(2,1,1)
plt.plot(x1,y1,'g--')
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Sine")

# plot2
x2=np.arange(0,40)
y2=np.cos(x2)
plt.subplot(2,1,2)
plt.plot(x2,y2,'r--')
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Cosine")
plt.show()


# bar plot
a = np.array(['Lipstick','Lipgloss','Eyeliner','Eyeshadow','Primer','Eyeshadow']) 
b = np.random.rand(6)  

plt.bar(a, b, color='b')
plt.xlabel('Products')
plt.ylabel('Sales')
plt.title('Bar Plot')
plt.show()


# histogram
a1=np.arange(0,35)
plt.hist(a1)
plt.title("histogram plot")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()


# pie chart
x1=[543,555,324,262,352,643]
color=['yellow','red','green','blue','brown','pink']
names=['Lipstick','Lipgloss','Eyeliner','Eyeshadow','Primer','Eyeshadow']
plt.pie(x1,colors=color,explode=(0.5,0,0,0,0,0.5),labels=names,autopct='%1.1f%%',labeldistance=0.75)
plt.show()
'''
