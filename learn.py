import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 30, 25]
# plt.plot(x,y,color='black',marker='*',ls=':')
# plt.title('basic prectice')
# plt.xlabel('x')
# plt.ylabel('y')
# plt.legend()
# plt.grid()
# plt.show()


subjects = ["Python", "SQL", "ML", "AI", "Git"]
hours = [40, 30, 25, 35, 15]
# plt.bar(subjects,hours,color='yellow')
# plt.title('basic prectice')
# plt.xlabel('subject')
# plt.ylabel('hours')
# # plt.legend()
# plt.grid()
# plt.show()

experience = [1, 2, 3, 4, 5, 6]
salary = [25000, 30000, 35000, 45000, 50000, 65000]
# plt.scatter(experience,salary,color='black',marker='*',ls=':')
# plt.title('basic prectice')
# plt.xlabel('experience')
# plt.ylabel('salary')
# plt.legend()
# plt.grid()
# plt.show()

# activities =(["Study", "Sleep", "Exercise", "Entertainment", "Other"])
# hours =np.array([6, 8, 1, 3, 6])
# plt.title('')
# plt.pie(hours,labels=activities)
# plt.show()

marks =np.array([45, 55, 67, 72, 80, 85, 90, 92, 65, 70,
         50, 60, 75, 88, 95, 40, 52, 68, 73, 82])
# plt.hist(marks)
# plt.show()

# months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

# company_a = [20, 25, 30, 28, 35, 40]
# company_b = [15, 22, 27, 32, 30, 38]
# plt.plot(months,company_a,color='blue',label='company_a',marker='*')
# plt.plot(company_b,color='red',label='company_b',marker='*')
# plt.show()


fig, axes = plt.subplots(2, 2, figsize=(10, 8))

# Line
axes[0, 0].plot(x, y)
axes[0, 0].set_title("Line Plot")

# Bar
axes[0, 1].bar(subjects, hours)
axes[0, 1].set_title("Bar Chart")

# Scatter
axes[1, 0].scatter(experience, salary)
axes[1, 0].set_title("Scatter Plot")

# Histogram
axes[1, 1].hist(marks, bins=5)
axes[1, 1].set_title("Histogram")

plt.tight_layout()
plt.show()