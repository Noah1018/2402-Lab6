from matplotlib import pyplot as plt
import pandas as pd

#1
students_A = pd.read_csv('students_A.csv')
students_B = pd.read_csv('students_B.csv')
attendance_A = pd.read_csv('attendance_A.csv')
attendance_B = pd.read_csv('attendance_B.csv')

#print(students_A.head())
#print(students_B.head())
#print(attendance_A.head())
#print(attendance_B.head())

#2
data_A = pd.merge(students_A, attendance_A, on='StudentID')
data_B = pd.merge(students_B, attendance_B, on='StudentID')

#3
all_students = pd.concat([data_A, data_B], ignore_index=True)

#4
all_students = all_students.drop_duplicates(subset='StudentID')

print("Amount of rows remaining: ", all_students.shape[0])

#5
print("Mean GPA:", all_students['GPA'].mean())
print("Median GPA:", all_students['GPA'].median())
print("Standard Deviation of GPA:", all_students['GPA'].std())

print("Average Attendance by Gender:\n", all_students.groupby('Gender')['Attendance (%)'].mean())

print("Maximum GPA:", all_students['GPA'].max())
print("Minimum GPA:", all_students['GPA'].min())


#6
Gender_mean = all_students.groupby('Gender')['GPA'].mean()
Gender_mean.plot(x='Gender', y='GPA', kind='bar', title='GPA by Gender')
plt.show()

all_students.plot(x='Name', y='Attendance (%)', kind='line', marker='o', linestyle='-', color='teal')
plt.show()

print("Correlation between GPA and Attendance: ", all_students[['GPA', 'Attendance (%)']].corr(method='pearson').loc['GPA', 'Attendance (%)'])

#7
"""
In this dataset, Females have a higher average GPA compared to Males based on the bar chart.
There is a strong positive correlation between attendance and GPA of around 80%, indicating that students with higher attendance tend to have higher GPAs. 
It is also shown that Females also have a higher average attendance rate compared to Males reinforcing the trend of higher attendance correlating with higher GPA and Females having a higher average GPA.
"""