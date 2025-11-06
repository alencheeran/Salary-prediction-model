import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv('c:/Users/cbijo/project/2cleaned_job_description.csv')

print(data.head())
print(data.info())

print(data.isnull().sum())
data['Salary Range'].value_counts().head(10).plot(kind='bar')
plt.title('Top Salary Ranges')
plt.xlabel('Salary Range')
plt.ylabel('Number of Jobs')
plt.show()
data.to_csv("final_cleaned_dataset.csv", index=False)
